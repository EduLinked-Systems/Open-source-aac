#!/usr/bin/env python3
"""Offline asset integrity and metadata validation. Uses Python standard library only."""
from pathlib import Path
import hashlib, json, re, sys, mimetypes
root = Path(__file__).resolve().parent.parent
catalog = json.loads((root / 'data/assets.json').read_text(encoding='utf-8'))
errors = []
seen = set()
assets = catalog.get('assets', [])
if len(assets) != 10: errors.append(f'Expected 10 records; found {len(assets)}')
for item in assets:
    key = item.get('id', '')
    if key in seen: errors.append(f'Duplicate ID: {key}')
    seen.add(key)
    if not re.fullmatch(r'EL-[A-Za-z0-9-]+-v\d{2}', key): errors.append(f'Bad ID: {key}')
    path = item.get('path', '')
    rel = Path(path)
    if rel.is_absolute() or '..' in rel.parts: errors.append(f'Unsafe path: {path}'); continue
    file = root / rel
    if file.name != key + '.webp': errors.append(f'Filename does not match ID: {path}')
    if not file.is_file(): errors.append(f'Missing image: {path}'); continue
    digest = hashlib.sha256(file.read_bytes()).hexdigest()
    if digest != item.get('sha256'): errors.append(f'SHA256 mismatch: {key}')
    if file.read_bytes()[:4] != b'RIFF' or file.read_bytes()[8:12] != b'WEBP': errors.append(f'Not WebP: {key}')
    if len(item.get('alt_text','').strip()) < 20: errors.append(f'Missing meaningful alt text: {key}')
    if not item.get('easy_read_purpose'): errors.append(f'Missing intended meaning: {key}')
    if not item.get('source'): errors.append(f'Missing source: {key}')
    if item.get('licence_status') not in ('pending-rights-verification','cleared'): errors.append(f'Unknown licence status: {key}')
    if item.get('licence_status') == 'pending-rights-verification' and item.get('licence') != 'NOASSERTION': errors.append(f'Premature licence claim: {key}')
    if item.get('language') != 'en-AU': errors.append(f'Unexpected language: {key}')
print(f'Validated {len(assets)} records; {len(errors)} errors')
for error in errors: print('ERROR:',error)
sys.exit(1 if errors else 0)
