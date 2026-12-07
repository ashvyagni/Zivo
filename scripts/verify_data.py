"""Check that a copy of the data has the same bytes the split was made from.

  python -I scripts/verify_data.py DATA_ROOT SPLIT.json      # exit 0 = identical
"""
import hashlib
import json
import os
import sys

root, split = sys.argv[1], json.load(open(sys.argv[2]))
d = split['meta']['root_split_dir']
ids = sorted(i for v in split['splits'].values() for i in v)
per_id = {}
for i in ids:
    hs = []
    for s in ('gt', 'degraded'):
        with open(os.path.join(root, d, s, i + '.npy'), 'rb') as f:
            hs.append(hashlib.sha256(f.read()).hexdigest())
    per_id[i] = hs[0] + hs[1]
digest = hashlib.sha256(json.dumps(per_id, sort_keys=True).encode()).hexdigest()
ok = digest == split['meta']['content_digest']
print(('OK' if ok else 'MISMATCH'), len(ids), 'pairs', digest)
sys.exit(0 if ok else 1)
