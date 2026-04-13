from pathlib import Path
import re
root = Path('.')
pattern = re.compile(r'(?:src|href)=["\']([^"\']+)["\']|url\(([^)]+)\)')
missing = []
for path in root.glob('*.html'):
    text = path.read_text(encoding='utf-8', errors='ignore')
    for m in pattern.finditer(text):
        ref = m.group(1) or m.group(2)
        if not ref:
            continue
        ref = ref.strip().strip('"\'')
        if ref.startswith(('data:','http://','https://','mailto:','#')):
            continue
        ref = ref.split('?',1)[0].split('#',1)[0]
        if ref.startswith('/'):
            resolved = root / ref.lstrip('/')
        else:
            resolved = path.parent / ref
        if not resolved.exists():
            missing.append((path, ref, resolved))
print('missing count', len(missing))
for p, ref, r in missing:
    print(p, ref, '->', r)
