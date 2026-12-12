import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPTS = Path(__file__).resolve().parents[1] / 'scripts'
sys.path.insert(0, str(SCRIPTS))
from l10n_common import compare, read_json, InputError, unicode_findings, token_signature, emit
from scan_project import scan

class ToolsTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def file(self, name, value, raw=False):
        p = self.root / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(value if raw else json.dumps(value, ensure_ascii=False), encoding='utf-8')
        return p

    def pair(self, a, b, ext='json'):
        return compare(self.file('en.'+ext,a), self.file('tr.'+ext,b))

    def codes(self, a, b, ext='json'):
        return {f['code'] for f in self.pair(a,b,ext)['findings']}

    def test_good_pair(self):
        self.assertEqual(self.pair({'hello':'Hello :name'}, {'hello':'Merhaba :name'})['status'],'PASS')

    def test_nested_and_missing(self):
        self.assertIn('missing_key',self.codes({'nested':{'x':'Hello'}}, {'nested':{'y':'Selam'}}))

    def test_pointer_collision(self):
        r=self.pair({'a/b':'Hello','a':{'b':'Hi'}},{'a/b':'Merhaba','a':{'b':'Selam'}})
        self.assertEqual(r['summary']['source_keys'],2)

    def test_duplicate_nested(self):
        with self.assertRaises(InputError): read_json(self.file('bad.json','{"x":{"a":1,"a":2}}',True))

    def test_bad_json(self):
        with self.assertRaises(InputError): read_json(self.file('bad.json','{"x":}',True))

    def test_invalid_constant(self):
        with self.assertRaises(InputError): read_json(self.file('bad.json','{"x":NaN}',True))

    def test_wrong_root(self):
        with self.assertRaises(InputError): read_json(self.file('bad.json',[]))

    def test_missing_placeholder(self):
        self.assertIn('placeholder_candidate_mismatch', self.codes({'x':'Hi :name'},{'x':'Merhaba'}))

    def test_printf_order(self):
        self.assertIn('placeholder_candidate_mismatch',self.codes({'x':'%s %d'},{'x':'%d %s'}))

    def test_printf_position_reorder(self):
        self.assertEqual(self.pair({'x':'%1$s %2$d messages'},{'x':'%2$d mesaj, %1$s'})['status'],'PASS')

    def test_mustache(self):
        self.assertEqual(self.pair({'x':'Hello {{ name }}'},{'x':'Merhaba {{name}}'})['status'],'PASS')

    def test_arb_plural(self):
        r=self.pair({'x':'{count, plural, one{One message} other{{count} messages}}'}, {'x':'{count, plural, =0{Mesaj yok} other{{count} mesaj}}'},'arb')
        self.assertEqual(r['summary']['errors'],0)

    def test_arb_metadata(self):
        codes=self.codes({'x':'Hi {name}','@x':{'placeholders':{'name':{'type':'String'}}}}, {'x':'Merhaba {name}','@x':{'placeholders':{'isim':{'type':'String'}}}},'arb')
        self.assertIn('placeholder_metadata_names_mismatch',codes)

    def test_arb_omission_warning(self):
        r=self.pair({'x':'Hi {name}','@x':{'placeholders':{'name':{'type':'String'}}}}, {'x':'Merhaba {name}'},'arb')
        self.assertEqual(r['status'],'REVIEW REQUIRED')

    def test_type_mismatch(self):
        self.assertIn('type_mismatch',self.codes({'x':'Yes'},{'x':False}))

    def test_blank(self):
        self.assertIn('blank_target',self.codes({'x':'Yes'},{'x':' '}))

    def test_same_value(self):
        self.assertEqual(self.pair({'x':'API'},{'x':'API'})['status'],'REVIEW REQUIRED')

    def test_unicode(self):
        self.assertIn('non_nfc',list(unicode_findings('s\u0327')))
        self.assertIn('possible_mojibake',list(unicode_findings('ÅŸ')))
        self.assertEqual(list(unicode_findings('İstanbul, ışık, Şişli')),[])

    def test_scan_no_values_or_secrets(self):
        self.file('lib/ui.dart',"Text('Save Changes');",True)
        self.file('node_modules/ui.dart',"Text('Save Changes');",True)
        self.file('private_token.json',{'secret':'HIDDEN'})
        self.file('.env','SECRET=HIDDEN',True)
        r=scan(self.root)
        self.assertEqual(r['files_read_or_attempted'],1)
        self.assertTrue(any(f['code']=='possible_english_ui_candidate' for f in r['findings']))
        self.assertNotIn('Save Changes',json.dumps(r))
        self.assertNotIn('HIDDEN',json.dumps(r))

    def test_scan_symlink(self):
        p=self.file('lib/a.dart',"Text('Cancel');",True)
        try: (self.root/'link.dart').symlink_to(p)
        except (OSError,NotImplementedError): self.skipTest('symlink unsupported')
        self.assertEqual(scan(self.root)['files_read_or_attempted'],1)

    def test_scan_limit(self):
        self.file('a.dart','Text("Save");',True); self.file('b.dart','Text("Cancel");',True)
        self.assertTrue(scan(self.root,limit=1)['truncated'])

    def test_no_overwrite(self):
        p=self.file('report.json',{'old':True})
        with self.assertRaises(FileExistsError): emit({'new':True},p)
        self.assertEqual(json.loads(p.read_text()),{'old':True})

    def test_cli_exit_codes(self):
        a=self.file('a.json',{'x':'Hi'}); b=self.file('b.json',{'x':'Selam'})
        cmd=[sys.executable,str(SCRIPTS/'audit_translations.py'),str(a),str(b)]
        self.assertEqual(subprocess.run(cmd,capture_output=True).returncode,0)
        self.file('b.json',{}); self.assertEqual(subprocess.run(cmd,capture_output=True).returncode,1)
        self.file('b.json','{',True); self.assertEqual(subprocess.run(cmd,capture_output=True).returncode,2)

if __name__=='__main__': unittest.main()
