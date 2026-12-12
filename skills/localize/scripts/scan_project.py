#!/usr/bin/env python3
"""Heuristic read-only inventory. Outputs file/line/code, never source snippets."""
import argparse
import os
from pathlib import Path
import re
import sys
from l10n_common import emit, unicode_findings, InputError

SKIP_DIRS = {'node_modules','vendor','build','dist','out','coverage','Pods','DerivedData','__pycache__','storage','logs','secrets','private','uploads','backups','fixtures','test-results','generated','gen','target','bin','obj','tests','test','__tests__'}
SUFFIX = {'.dart','.php','.js','.jsx','.ts','.tsx','.vue','.svelte','.html','.htm','.xml','.arb','.json','.swift','.kt','.kts','.java','.strings','.stringsdict','.xcstrings','.yaml','.yml','.po'}
SENSITIVE = re.compile(r'(?:secret|credential|password|passwd|private|token|service[-_]?account|google-services|googleservice-info|firebase-admin|dump|backup|auth[-_]?config)', re.I)
GENERATED = re.compile(r'(?:\.g\.dart|\.freezed\.dart|\.min\.[jc]s|\.map|\.generated\.|app_localizations.*\.dart|package-lock\.json|composer\.lock|pubspec\.lock|pnpm-lock\.yaml|yarn\.lock)$', re.I)
# UI literal patterns are intentionally broad; language is not inferred from Latin letters.
LITERAL = re.compile(r'''(?:\b(?:Text|TextSpan|Tooltip|SnackBar|AlertDialog|TextButton|Label|Toast|Alert|setTitle|setMessage|toast\.\w+|label|placeholder|hintText|errorText|helperText|aria-label|alt|title|message)\s*(?:\(|:|=|->)\s*['"][^'"\n]*[A-Za-zÇĞİÖŞÜçğıöşü][^'"\n]*['"]|>\s*[A-Za-zÇĞİÖŞÜçğıöşü][^<>{}\n]{1,100}<)''')
ENGLISH = re.compile(r'\b(?:Save Changes|Something went wrong|No results found|Sign in|Sign up|Forgot password|Try again|Loading|Settings|Cancel|Delete|Submit|Continue|Invalid credentials|Please wait|Next|Back)\b', re.I)


def scan(root, max_bytes=512*1024, limit=10000):
    root = Path(root).resolve(strict=True)
    if not root.is_dir():
        raise InputError('project root must be a directory')
    results = []
    skipped = {'excluded_or_symlink_files': 0, 'large_files': 0, 'read_errors': 0, 'excluded_directories': 0}
    count = 0; truncated = False
    def onerror(_):
        skipped['read_errors'] += 1
    for directory, dirs, files in os.walk(root, followlinks=False, onerror=onerror):
        folder = Path(directory)
        keep = [d for d in sorted(dirs) if not d.startswith('.') and d not in SKIP_DIRS and not SENSITIVE.search(d) and not (folder/d).is_symlink()]
        skipped['excluded_directories'] += len(dirs)-len(keep)
        dirs[:] = keep
        for name in sorted(files):
            p = folder/name
            if p.is_symlink() or name.startswith('.') or p.suffix.lower() not in SUFFIX or SENSITIVE.search(name) or GENERATED.search(name):
                skipped['excluded_or_symlink_files'] += 1
                continue
            if count >= limit:
                truncated = True; break
            rel = p.relative_to(root).as_posix()
            try:
                if not p.is_file() or p.stat().st_size > max_bytes:
                    skipped['large_files'] += 1; continue
                count += 1
                try:
                    data = p.read_text(encoding='utf-8-sig')
                except UnicodeDecodeError:
                    results.append({'path': rel, 'code': 'not_utf8', 'line': None}); continue
                for i, line in enumerate(data.splitlines(), 1):
                    for code in unicode_findings(line):
                        results.append({'path': rel, 'line': i, 'code': code})
                    if LITERAL.search(line):
                        results.append({'path': rel, 'line': i, 'code': 'ui_literal_candidate'})
                        if ENGLISH.search(line):
                            results.append({'path': rel, 'line': i, 'code': 'possible_english_ui_candidate'})
                    if len(results) >= 20000:
                        truncated = True; break
            except OSError:
                skipped['read_errors'] += 1
            if truncated: break
        if truncated: break
    return {'tool': 'project-scan', 'root': str(root), 'status': 'REVIEW REQUIRED',
            'scope': 'heuristic source scan only; no AST, key usage proof, runtime or language classification; excluded directories/resources need explicit inspection when relevant',
            'files_read_or_attempted': count, 'skipped': skipped, 'truncated': truncated,
            'finding_count': len(results), 'findings': results}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('root'); p.add_argument('--output'); p.add_argument('--max-bytes', type=int, default=512*1024)
    p.add_argument('--max-files', type=int, default=10000)
    args = p.parse_args()
    if not 1 <= args.max_bytes <= 10*1024*1024 or not 1 <= args.max_files <= 100000:
        p.error('limits must be positive and at most 10 MiB/file and 100000 files')
    try:
        emit(scan(args.root, args.max_bytes, args.max_files), args.output)
        return 0
    except (OSError, InputError) as exc:
        print(f'Input/execution error: {exc}', file=sys.stderr); return 2

if __name__ == '__main__':
    raise SystemExit(main())
