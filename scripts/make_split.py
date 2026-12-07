"""Write a fixed train/val/test split of the labelled pairs.

  python -I scripts/make_split.py DATA_ROOT SPLIT_DIR OUT.json [--seed 0] [--val 0.1] [--test 0.1]

Exact-duplicate pairs stay in one split. Refuses to overwrite OUT.json.
"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src'))
from zivo.data import make_split  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument('root')
ap.add_argument('split_dir')
ap.add_argument('out')
ap.add_argument('--seed', type=int, default=0)
ap.add_argument('--val', type=float, default=0.1)
ap.add_argument('--test', type=float, default=0.1)
ap.add_argument('--groups', help='JSON with a "groups" list of id lists to keep together (near_dup_groups.py)')
a = ap.parse_args()
if os.path.exists(a.out):
    sys.exit(f'{a.out} exists; splits are frozen once made')
extra = json.load(open(a.groups))['groups'] if a.groups else None
body = make_split(a.root, a.split_dir, {'test': a.test, 'val': a.val, 'train': 1 - a.val - a.test}, a.seed, extra)
if a.groups:
    import hashlib
    body['meta']['groups_file'] = a.groups
    body['meta']['groups_sha256'] = hashlib.sha256(open(a.groups, 'rb').read()).hexdigest()
json.dump(body, open(a.out, 'w'), indent=1)
print(json.dumps({'hash': body['hash'], **{k: len(v) for k, v in body['splits'].items()},
                  **{k: body['meta'][k] for k in ('n_pairs', 'n_groups_gt1')},
                  'unpaired_gt': len(body['meta']['unpaired_gt']),
                  'unpaired_degraded': len(body['meta']['unpaired_degraded'])}))
