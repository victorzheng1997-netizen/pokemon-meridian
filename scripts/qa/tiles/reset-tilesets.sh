#!/bin/sh
# Put game/ tilesets back to HEAD and the engine's secondary sheets back to vanilla where game/ has no copy.
set -e
git checkout -- game/data/tilesets && git clean -fdq game/data/tilesets
.local/venv/bin/python3 - <<'PY'
import json, subprocess
from pathlib import Path
E = Path('.local/engine'); p = Path('.local/content-hashes.json'); j = json.load(open(p)); d = j.get('files', j)
for s in sorted((E / 'data/tilesets/secondary').iterdir()):
    for f in ('tiles.png', 'metatiles.bin', 'metatile_attributes.bin'):
        rel = f'data/tilesets/secondary/{s.name}/{f}'
        if not Path('game', rel).exists():
            r = subprocess.run(['git', '-C', str(E), 'diff', '--quiet', '--', rel])
            if r.returncode:
                subprocess.run(['git', '-C', str(E), 'checkout', '--', rel], check=True); print('restored', rel)
            d.pop(rel, None)
json.dump(j, open(p, 'w'), indent=2, sort_keys=True)
PY
