"""Evaluate a run or the no-training identity baseline on one split.

  python -I scripts/evaluate.py CONFIG.yaml --split val --run runs/full_s0      # trained model (best.pt)
  python -I scripts/evaluate.py CONFIG.yaml --split val --identity              # degraded (bicubic-upsampled if needed) vs GT

The test split is for the single final report; evaluating it needs --i-mean-test.
Writes <run>/eval_<split>.json, or runs/identity_<split>.json for the baseline.
"""
import argparse
import json
import os
import sys

import numpy as np
import torch
import torch.nn.functional as F
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'src'))
from zivo.data import PairedNpy  # noqa: E402
from zivo.metrics import all_metrics  # noqa: E402
from zivo.arch import build  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('config')
    ap.add_argument('--split', required=True, choices=['train', 'val', 'test'])
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument('--run')
    g.add_argument('--identity', action='store_true')
    ap.add_argument('--i-mean-test', action='store_true')
    a = ap.parse_args()
    if a.split == 'test' and not a.i_mean_test:
        sys.exit('refusing to touch the test split without --i-mean-test')
    cfg = yaml.safe_load(open(a.config))
    d = cfg['data']
    split = json.load(open(os.path.join(ROOT, d['split_file'])))
    ds = PairedNpy(os.path.join(ROOT, d['root']), split['meta']['root_split_dir'], split['splits'][a.split], d['norm'])
    up = cfg['model'].get('upscale', 1)
    if a.run:
        rc = json.load(open(os.path.join(a.run, 'config.json')))
        if rc['split_hash'] != split['hash']:
            sys.exit('split hash differs from the one this run was trained on')
        model = build(rc["model"])
        model.load_state_dict(torch.load(os.path.join(a.run, 'best.pt'), map_location='cpu', weights_only=True))
        model.eval()
    rows = {}
    with torch.no_grad():
        for i in range(len(ds)):
            lq, gt, name = ds[i]
            x = lq[None]
            if a.run:
                p = model(x)
            else:
                p = F.interpolate(x, scale_factor=up, mode='bicubic', align_corners=False) if up != 1 else x
            rows[name] = all_metrics(p[0, 0].numpy(), gt[0].numpy(), float(d['data_range']))
    summ = {k: {'mean': float(np.mean([r[k] for r in rows.values()])),
                'std': float(np.std([r[k] for r in rows.values()]))} for k in next(iter(rows.values()))}
    out = {'split': a.split, 'n': len(rows), 'split_hash': split['hash'], 'summary': summ, 'per_image': rows}
    path = (os.path.join(a.run, f'eval_{a.split}.json') if a.run
            else os.path.join(ROOT, cfg.get('runs_dir', 'runs'), f'identity_{a.split}.json'))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    json.dump(out, open(path, 'w'), indent=1)
    print(json.dumps({'n': len(rows), **summ}))


if __name__ == '__main__':
    main()
