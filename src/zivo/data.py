"""Paired .npy dataset (layout: <root>/<split_dir>/{gt,degraded}/<id>.npy) and split files.

Normalisation is explicit: x -> (x - offset) / scale, from the config. Nothing is clipped.
"""
import hashlib
import json
import os
import random

import numpy as np
import torch
from torch.utils.data import Dataset


def load_npy(path):
    return np.load(path, allow_pickle=False).astype(np.float32)


def list_pairs(root, split_dir):
    gd, dd = (os.path.join(root, split_dir, s) for s in ('gt', 'degraded'))
    g = {f[:-4] for f in os.listdir(gd) if f.endswith('.npy') and not f.startswith('._')}
    d = {f[:-4] for f in os.listdir(dd) if f.endswith('.npy') and not f.startswith('._')}
    return sorted(g & d), sorted(g - d), sorted(d - g)


def make_split(root, split_dir, fractions, seed, extra_groups=None):
    """Group pairs whose GT bytes are identical, plus any `extra_groups` (lists of ids, e.g. near-duplicate
    scenes), so a group never spans splits."""
    ids, only_gt, only_deg = list_pairs(root, split_dir)
    groups, per_id = {}, {}
    for i in ids:
        hs = {}
        for s in ('gt', 'degraded'):
            with open(os.path.join(root, split_dir, s, i + '.npy'), 'rb') as f:
                hs[s] = hashlib.sha256(f.read()).hexdigest()
        per_id[i] = hs['gt'] + hs['degraded']
        groups.setdefault(hs['gt'], []).append(i)
    if extra_groups:
        key_of = {i: k for k, v in groups.items() for i in v}
        for eg in extra_groups:
            ks = sorted({key_of[i] for i in eg if i in key_of})
            for k in ks[1:]:
                for i in groups.pop(k):
                    groups[ks[0]].append(i)
                    key_of[i] = ks[0]
    keys = sorted(groups)
    random.Random(seed).shuffle(keys)
    out, start = {}, 0
    names = list(fractions)
    for n, name in enumerate(names):
        end = len(keys) if n == len(names) - 1 else start + round(fractions[name] * len(keys))
        out[name] = sorted(i for k in keys[start:end] for i in groups[k])
        start = end
    meta = {'root_split_dir': split_dir, 'seed': seed, 'fractions': fractions,
            'n_pairs': len(ids), 'n_groups_gt1': sum(len(v) > 1 for v in groups.values()),
            'n_groups': len(groups), 'extra_groups': len(extra_groups or []),
            # Checks that a copy of the data (e.g. on the workstation) has the same bytes.
            'content_digest': hashlib.sha256(json.dumps(per_id, sort_keys=True).encode()).hexdigest(),
            'unpaired_gt': only_gt, 'unpaired_degraded': only_deg}
    body = {'meta': meta, 'splits': out}
    body['hash'] = hashlib.sha256(json.dumps(out, sort_keys=True).encode()).hexdigest()
    return body


class PairedNpy(Dataset):
    def __init__(self, root, split_dir, ids, norm, patch=None, augment=False):
        self.dir = os.path.join(root, split_dir)
        self.ids, self.patch, self.augment = list(ids), patch, augment
        self.off, self.scale = float(norm['offset']), float(norm['scale'])

    def __len__(self):
        return len(self.ids)

    def __getitem__(self, i):
        name = self.ids[i]
        gt = (load_npy(os.path.join(self.dir, 'gt', name + '.npy')) - self.off) / self.scale
        lq = (load_npy(os.path.join(self.dir, 'degraded', name + '.npy')) - self.off) / self.scale
        r = gt.shape[0] // lq.shape[0]  # integer GT/input scale (1 if same size)
        if self.patch:
            p = self.patch // r
            y, x = random.randint(0, lq.shape[0] - p), random.randint(0, lq.shape[1] - p)
            lq, gt = lq[y:y + p, x:x + p], gt[y * r:(y + p) * r, x * r:(x + p) * r]
        if self.augment:
            k = random.randint(0, 3)
            lq, gt = np.rot90(lq, k), np.rot90(gt, k)
            if random.random() < 0.5:
                lq, gt = lq[:, ::-1], gt[:, ::-1]
        return (torch.from_numpy(np.ascontiguousarray(lq))[None],
                torch.from_numpy(np.ascontiguousarray(gt))[None], name)
