"""Verify a complete, extracted copy of the public listening archive using Python 3."""
from pathlib import Path
import hashlib, json, sys
root = Path(__file__).resolve().parent
rows = json.loads((root / 'tracks.json').read_text(encoding='utf-8'))
found = set()
for row in rows:
    path = (root / row['file']).resolve()
    if root not in path.parents or path in found or not path.is_file():
        sys.exit('Invalid or missing entry: ' + row['file'])
    if hashlib.sha256(path.read_bytes()).hexdigest() != row['sha256']:
        sys.exit('File changed: ' + row['file'])
    found.add(path)
media = {p.resolve() for p in root.rglob('*') if p.suffix.lower() in ('.mp3','.wav')}
if found != media:
    sys.exit('Unindexed audio files')
display = (root / 'tracks.js').read_text(encoding='utf-8').strip()
if json.loads(display.split('=',1)[1].rstrip(';')) != [{k:v for k,v in row.items() if k!='sha256'} for row in rows]:
    sys.exit('Player index differs from manifest')
print(f'{len(found)} verified audio files, {len(set(r["version"] for r in rows))} versions')
