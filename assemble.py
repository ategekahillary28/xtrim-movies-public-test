from pathlib import Path
p = Path('app_parts')
parts = sorted(p.glob('*.txt'))
assert len(parts) == 9
Path('app.py').write_text(''.join(x.read_text() for x in parts))
