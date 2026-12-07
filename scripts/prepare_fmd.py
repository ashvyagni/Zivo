#!/usr/bin/env python3
"""Convert extracted FMD to ZIVO's paired .npy layout plus a frozen split file.

  python -I scripts/prepare_fmd.py FMD_DIR OUT_ROOT SPLIT.json [--noise raw] [--captures 50]

FMD_DIR holds _x_<type>/<type>/{raw,avg2,...,gt}/<fov>/*.png (as extracted by the download script).
Layout and split follow the official loader (denoising/utils/data_loader.py, fetched 2026-12-03):
20 FOVs x 50 captures per type, clean target gt/<fov>/avg50.png, test FOV = 19.
Val = FOV 18 (held out from train so the official test FOV is never used for selection).
Outputs uint8 arrays (use norm scale 255); GT is repeated per capture so pairs stay 1:1.
Refuses to overwrite.
"""
import argparse
import hashlib
import json
import os
import sys

import numpy as np
from PIL import Image

TEST_FOV, VAL_FOV = 19, 18


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('fmd_dir')
    ap.add_argument('out_root')
    ap.add_argument('split_out')
    ap.add_argument('--noise', default='raw', choices=('raw', 'avg2', 'avg4', 'avg8', 'avg16'))
    ap.add_argument('--captures', type=int, default=50)
    a = ap.parse_args()
    split_dir = 'fmd_' + a.noise
    out = os.path.join(a.out_root, split_dir)
    if os.path.exists(out) or os.path.exists(a.split_out):
        sys.exit(f'{out} or {a.split_out} exists; refusing to overwrite')
    for s in ('gt', 'degraded'):
        os.makedirs(os.path.join(out, s))
    types = sorted(d[3:] for d in os.listdir(a.fmd_dir) if d.startswith('_x_') and d != '_x_test_mix')
    splits, per_id = {'train': [], 'val': [], 'test': []}, {}
    for t in types:
        base = os.path.join(a.fmd_dir, '_x_' + t, t)
        for fov in range(1, 21):
            gt = np.array(Image.open(os.path.join(base, 'gt', str(fov), 'avg50.png')))
            caps = sorted(f for f in os.listdir(os.path.join(base, a.noise, str(fov))) if f.endswith('.png'))
            for c, f in enumerate(caps[:a.captures]):
                lq = np.array(Image.open(os.path.join(base, a.noise, str(fov), f)))
                if gt.dtype != np.uint8 or lq.dtype != np.uint8 or gt.shape != lq.shape or gt.ndim != 2:
                    sys.exit(f'unexpected image {t} {fov} {f}: {gt.dtype} {lq.dtype} {gt.shape} {lq.shape}')
                i = f'{t}_f{fov:02d}_c{c:02d}'
                hs = []
                for s, arr in (('gt', gt), ('degraded', lq)):
                    p = os.path.join(out, s, i + '.npy')
                    np.save(p, arr)
                    hs.append(hashlib.sha256(open(p, 'rb').read()).hexdigest())
                per_id[i] = hs[0] + hs[1]
                splits['test' if fov == TEST_FOV else 'val' if fov == VAL_FOV else 'train'].append(i)
        print(t, 'done', flush=True)
    splits = {k: sorted(v) for k, v in splits.items()}
    meta = {'root_split_dir': split_dir, 'source': 'FMD (Zhang et al. CVPR 2019), official layout',
            'noise': a.noise, 'captures_per_fov': a.captures, 'test_fov': TEST_FOV, 'val_fov': VAL_FOV,
            'types': types, 'n_pairs': len(per_id), 'dtype': 'uint8 (norm scale 255)',
            'content_digest': hashlib.sha256(json.dumps(per_id, sort_keys=True).encode()).hexdigest(),
            'note': 'split by FOV: all captures of one FOV share a GT and stay in one split'}
    body = {'meta': meta, 'splits': splits,
            'hash': hashlib.sha256(json.dumps(splits, sort_keys=True).encode()).hexdigest()}
    json.dump(body, open(a.split_out, 'w'), indent=1)
    print(json.dumps({'hash': body['hash'], **{k: len(v) for k, v in splits.items()}}))


if __name__ == '__main__':
    main()
