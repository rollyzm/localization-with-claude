"""Read-only static helpers. No third-party imports, network or project execution."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re
import sys
import unicodedata

MAX_BYTES = 10 * 1024 * 1024

class InputError(ValueError):
    pass


def strict_object(pairs):
    out = {}
    for key, value in pairs:
        if key in out:
            raise InputError('duplicate JSON object key: ' + repr(key))
        out[key] = value
    return out


def invalid_constant(_):
    raise InputError('nonstandard JSON numeric constant')


def read_json(path):
    p = Path(path)
    if p.suffix.lower() not in {'.json', '.arb'}:
        raise InputError('only explicit JSON/ARB resource files are supported')
    if not p.is_file() or p.stat().st_size > MAX_BYTES:
        raise InputError('missing/not regular file or exceeds 10 MiB limit')
    try:
        data = json.loads(p.read_text(encoding='utf-8-sig'), object_pairs_hook=strict_object,
                          parse_constant=invalid_constant)
    except json.JSONDecodeError as exc:
        raise InputError(f'JSON syntax error at line {exc.lineno}, column {exc.colno}') from None
    if not isinstance(data, dict):
        raise InputError('resource root must be a JSON object')
    return data


def pointer(parts):
    return '/' + '/'.join(str(x).replace('~', '~0').replace('/', '~1') for x in parts)


def flatten(data, arb=False, prefix=()):
    """Flatten nested JSON objects; arrays and nonstring leaves are flagged for review."""
    out = {}
    for k, v in data.items():
        if arb and not prefix and k.startswith('@'):
            continue
        path = prefix + (k,)
        if isinstance(v, dict) and v and not arb:
            out.update(flatten(v, False, path))
        else:
            out[pointer(path)] = v
    return out


# These patterns are deliberately limited; not an ICU or template parser.
NAMED = re.compile(r'(?<![\w:/])(:[A-Za-z_][A-Za-z_0-9]*)\b')
BRACE = re.compile(r'(?<![{$])\{\s*([A-Za-z_][\w.]*)\s*(?=\}|,\s*(?:plural|select|selectordinal|number|date|time)\b)')
MUSTACHE = re.compile(r'\{\{\s*(-?\s*[A-Za-z_][\w.]*)\s*(?:,[^{}]*)?\}\}')
DOLLAR_BRACE = re.compile(r'\$\{\s*([A-Za-z_][\w.]*)\s*\}')
DOLLAR = re.compile(r'(?<![\w$])\$([A-Za-z_][A-Za-z_0-9]*)\b')
PRINTF = re.compile(r'%%|%(?:(\d+)\$)?[-+ #0\']*(?:\d+|\*)?(?:\.(?:\d+|\*))?(?:hh|ll|[hlLzjt])?([bcdeEfFgGiosuxX@])')
MOJIBAKE = re.compile(r'\ufffd|Ã[\u0080-\u00bf]|Â[\u0080-\u00bf]|Ä[\u0080-\u00bf\u0131]|Å[\u0080-\u00bf\u0178]|â[\u0080-\u00bf\u20ac]')
BIDI = re.compile(r'[\u202a-\u202e\u2066-\u2069]')


def token_signature(s, arb=False):
    """Argument identities, not branch counts. Double braces ambiguous in nested ICU.
    ARB uses simple brace candidates plus metadata; other formats may need review.
    """
    result = {}
    # URL/time examples can contain colon/dollar tokens; report as candidate, not proof.
    result['colon'] = set(NAMED.findall(s)) if not arb else set()
    result['mustache'] = set(re.sub(r'\s+', '', x) for x in MUSTACHE.findall(s)) if not arb else set()
    masked = DOLLAR_BRACE.sub('', s)
    if not arb:
        masked = MUSTACHE.sub('', masked)
    # In nested ICU, '{{count}' can be branch-open + argument-open.
    result['brace'] = set(re.findall(r'\{\s*([A-Za-z_][\w.]*)\s*(?=\}|,\s*(?:plural|select|selectordinal|number|date|time)\b)', masked)) if arb else set(BRACE.findall(masked))
    result['dollar_brace'] = set(DOLLAR_BRACE.findall(s)) if not arb else set()
    result['dollar'] = set(DOLLAR.findall(s)) if not arb else set()
    # Preserve order of non-positional specifiers and counts of numbered specifiers.
    result['printf_order'] = []
    result['printf_position'] = Counter()
    for m in PRINTF.finditer(s) if not arb else []:
        if m.group() == '%%':
            continue
        if m.group(1):
            result['printf_position'][(m.group(1), m.group(2))] += 1
        else:
            result['printf_order'].append(m.group(2))
    return result


def unicode_findings(s):
    if MOJIBAKE.search(s):
        yield 'possible_mojibake'
    if unicodedata.normalize('NFC', s) != s:
        yield 'non_nfc'
    if BIDI.search(s):
        yield 'bidi_control'
    if any(unicodedata.category(c) == 'Cc' and c not in '\n\r\t' for c in s):
        yield 'unexpected_control'
    if any(0xD800 <= ord(c) <= 0xDFFF for c in s):
        yield 'unpaired_surrogate'


def emit(report, output=None):
    # Exclusive creation: never overwrite existing files (including symlinks).
    body = json.dumps(report, ensure_ascii=True, indent=2) + '\n'
    if output:
        with Path(output).open('x', encoding='utf-8') as stream:
            stream.write(body)
    else:
        sys.stdout.write(body)


def compare(source, target, placeholders_only=False):
    src = read_json(source)
    dst = read_json(target)
    arb = Path(source).suffix.lower() == '.arb'
    if arb != (Path(target).suffix.lower() == '.arb'):
        raise InputError('compare matching formats: ARB with ARB or JSON with JSON')
    a, b = flatten(src, arb), flatten(dst, arb)
    findings = []
    def add(code, key, severity='error', **extra):
        findings.append(dict(code=code, key=key, severity=severity, **extra))
    for key in sorted(a.keys() - b.keys()):
        if not placeholders_only:
            add('missing_key', key)
    for key in sorted(b.keys() - a.keys()):
        if not placeholders_only:
            add('extra_key', key, 'warning')
    matched = 0
    for key in sorted(a.keys() & b.keys()):
        v, w = a[key], b[key]
        if not isinstance(v, str) or not isinstance(w, str):
            if not placeholders_only:
                add('type_mismatch' if type(v) is not type(w) else 'non_string_leaf', key,
                    'error' if type(v) is not type(w) or isinstance(v, str) != isinstance(w, str) else 'warning')
            continue
        if w.strip():
            matched += 1
        if not placeholders_only:
            if not w.strip() and v.strip():
                add('blank_target', key)
            if v == w and v.strip():
                add('identical_value_candidate', key, 'warning')
        left, right = token_signature(v, arb), token_signature(w, arb)
        for kind in left:
            if left[kind] != right[kind]:
                # Brace candidates in ICU can be literal/branch words. Framework validation is authoritative.
                complex_icu = bool(re.search(r',\s*(?:plural|select|selectordinal)\b', v + w))
                severity = 'warning' if kind == 'brace' and complex_icu else 'error'
                add('placeholder_candidate_mismatch', key, severity, format=kind)
    if arb:
        for k in sorted(set(src) | set(dst)):
            if not k.startswith('@') or k.startswith('@@'):
                continue
            am, bm = src.get(k), dst.get(k)
            if bm is None:
                if isinstance(am, dict) and am.get('placeholders'):
                    # Flutter permits target metadata omission; review, not mandatory parity.
                    add('target_metadata_omitted', pointer((k,)), 'warning')
                continue
            if not isinstance(bm, dict):
                add('invalid_metadata', pointer((k,)))
                continue
            if isinstance(am, dict):
                ap, bp = am.get('placeholders', {}), bm.get('placeholders', {})
                if not isinstance(ap, dict) or not isinstance(bp, dict):
                    add('invalid_placeholder_metadata', pointer((k,)))
                    continue
                if 'placeholders' in bm and set(ap) != set(bp):
                    add('placeholder_metadata_names_mismatch', pointer((k,)))
                for name in set(ap) & set(bp):
                    if not isinstance(ap[name], dict) or not isinstance(bp[name], dict):
                        add('invalid_placeholder_metadata', pointer((k, name)))
                        continue
                    for field in ('type', 'format', 'optionalParameters', 'isCustomDateFormat'):
                        if field in bp[name] and ap[name].get(field) != bp[name][field]:
                            add('placeholder_metadata_contract_changed', pointer((k, name)), 'warning', field=field)
    if not placeholders_only:
        for key, val in sorted(b.items()):
            if isinstance(val, str):
                for code in unicode_findings(val):
                    add(code, key, 'error' if code == 'unpaired_surrogate' else 'warning')
    findings.sort(key=lambda f: (f['key'], f['code'], f.get('format', ''), f.get('field', '')))
    summary = {
        'source_keys': len(a), 'target_keys': len(b),
        'matching_nonblank_string_keys': matched,
        'source_string_keys': sum(isinstance(v, str) for v in a.values()),
        'blank_targets': sum(isinstance(a[k], str) and isinstance(b[k], str) and bool(a[k].strip()) and not b[k].strip() for k in a.keys() & b.keys()),
        'type_mismatches': sum(type(a[k]) is not type(b[k]) for k in a.keys() & b.keys()),
        'identical_value_candidates': sum(isinstance(a[k], str) and a[k] == b[k] and bool(a[k].strip()) for k in a.keys() & b.keys()),
        'missing_keys': len(a.keys() - b.keys()), 'extra_keys': len(b.keys() - a.keys()),
        'errors': sum(f['severity'] == 'error' for f in findings),
        'warnings': sum(f['severity'] == 'warning' for f in findings),
    }
    return dict(tool='placeholder-check' if placeholders_only else 'resource-audit',
                format='ARB' if arb else 'JSON', source=str(source), target=str(target),
                status='FAIL' if summary['errors'] else ('REVIEW REQUIRED' if summary['warnings'] else 'PASS'),
                scope='static explicit pair only; no full ICU parser, semantic translation, key usage or runtime checks',
                summary=summary, findings=findings)


def pair_cli(placeholders_only=False):
    parser = argparse.ArgumentParser(description='Compare explicit JSON/ARB resource pair without writing project files.')
    parser.add_argument('source'); parser.add_argument('target')
    parser.add_argument('--output', help='new JSON report path (must not exist)')
    args = parser.parse_args()
    try:
        report = compare(args.source, args.target, placeholders_only)
        emit(report, args.output)
        return 1 if report['summary']['errors'] else 0
    except (InputError, OSError, UnicodeError, RecursionError) as exc:
        # No source value snippets or tracebacks. Duplicate key names may be shown.
        print(f'Input/execution error: {exc}', file=sys.stderr)
        return 2
