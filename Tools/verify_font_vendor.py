#!/usr/bin/env python3
"""Offline custody check for a vendoring wave; does not admit runtime resources."""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def check(lock_path: Path, root: Path):
    lock = json.loads(lock_path.read_text(encoding='utf-8'))
    vendor = root / lock['root']
    if not vendor.resolve().is_relative_to(root.resolve()) or vendor.is_symlink():
        raise ValueError('unsafe vendor root')
    expected = set()
    ids, selectors = set(), set()
    counts = dict(families=0, files=0, fontFiles=0, bytes=0, fontBytes=0)
    for family in lock['families']:
        ident = family['id']
        if Path(ident).name != ident or ident in ('.', '..') or ident in ids:
            raise ValueError('invalid or duplicate family id: ' + ident)
        if family['selector'] in selectors:
            raise ValueError('duplicate selector: ' + family['selector'])
        ids.add(ident); selectors.add(family['selector'])
        counts['families'] += 1
        license_count = font_count = 0
        for item in family['files']:
            name = item['filename']
            if Path(name).name != name or name in ('.', '..'):
                raise ValueError('invalid filename: ' + name)
            path = vendor / ident / name
            if path in expected or not path.is_file() or path.is_symlink() or path.parent.is_symlink() or not path.resolve().is_relative_to(vendor.resolve()):
                raise ValueError('duplicate, missing or unsafe file: ' + str(path))
            expected.add(path)
            data = path.read_bytes()
            if len(data) != item['bytes'] or hashlib.sha256(data).hexdigest() != item['sha256']:
                raise ValueError('size or SHA-256 mismatch: ' + str(path))
            git_sha = hashlib.sha1(f'blob {len(data)}\0'.encode() + data).hexdigest()
            if git_sha != item['gitBlobSha']:
                raise ValueError('upstream Git blob mismatch: ' + str(path))
            counts['files'] += 1; counts['bytes'] += len(data)
            if item['kind'] == 'font':
                font_count += 1; counts['fontFiles'] += 1; counts['fontBytes'] += len(data)
                if data[:4] not in (b'\x00\x01\x00\x00', b'OTTO', b'ttcf', b'true'):
                    raise ValueError('not an SFNT font: ' + str(path))
            elif item['kind'] == 'license':
                license_count += 1
                if family['license'] == 'OFL-1.1' and b'SIL OPEN FONT LICENSE' not in data.upper():
                    raise ValueError('missing OFL notice: ' + str(path))
        if not license_count or not font_count:
            raise ValueError('family lacks license or font: ' + ident)
    actual = set(p for p in vendor.rglob('*') if p.is_file() or p.is_symlink())
    if actual != expected:
        raise ValueError('unlocked or missing artifacts: ' + str(sorted(str(p) for p in actual ^ expected)))
    if counts != lock['counts']:
        raise ValueError('lock counts mismatch')
    return {'status': 'PASS_VENDOR_BYTES_ONLY', 'wave': lock['wave'], **counts, 'runtimeAdmission': False}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('lock', type=Path)
    parser.add_argument('--root', type=Path, default=ROOT)
    args = parser.parse_args()
    print(json.dumps(check(args.lock, args.root.resolve()), indent=2))

if __name__ == '__main__':
    main()
