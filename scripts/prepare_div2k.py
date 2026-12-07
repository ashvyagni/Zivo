#!/usr/bin/env python3
"""Convert extracted DIV2K HR PNGs to grayscale uint8 .npy (BT.601 luma) plus a manifest.

  python -I scripts/prepare_div2k.py SRC_DIR OUT_DIR

SRC_DIR holds <4-digit id>.png (DIV2K_train_HR or DIV2K_valid_HR). Refuses to overwrite.
Split used by ZIVO (configs/div2k/div2k_split.json): official train 0001-0800 = train; official valid
0801-0850 = val, 0851-0900 = test (DIV2K's own test HR is not public).
Licence (DIV2K site): academic research purpose only; image copyright stays with the original owners.
"""
import argparse
import hashlib
import json
import os
import re
import sys

import numpy as np
from PIL import Image


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('src_dir')
    ap.add_argument('out_dir')
    a = ap.parse_args()
    if os.path.exists(a.out_dir):
        sys.exit(f'refusing to overwrite {a.out_dir}')
    names = sorted(f for f in os.listdir(a.src_dir) if re.fullmatch(r'\d{4}\.png', f))
    if not names:
        sys.exit('no DIV2K pngs found')
    os.makedirs(a.out_dir)
    files = {}
    for f in names:
        with Image.open(os.path.join(a.src_dir, f)) as im:
            rgb = np.asarray(im.convert('RGB'), dtype=np.float32)
        y = np.clip(np.round(rgb @ np.array([0.299, 0.587, 0.114], np.float32)), 0, 255).astype(np.uint8)
        p = os.path.join(a.out_dir, f[:-4] + '.npy')
        np.save(p, y)
        files[f[:-4]] = {'sha256': hashlib.sha256(open(p, 'rb').read()).hexdigest(), 'h': y.shape[0], 'w': y.shape[1]}
    json.dump({'source': os.path.basename(os.path.normpath(a.src_dir)), 'luma': 'BT.601, uint8, use norm scale 255',
               'files': files}, open(os.path.join(a.out_dir, 'manifest.json'), 'w'), indent=1)
    print(f'{len(files)} images -> {a.out_dir}')


if __name__ == '__main__':
    main()
