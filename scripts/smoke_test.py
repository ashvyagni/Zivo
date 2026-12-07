"""Plumbing-only smoke test on synthetic pairs. Reports no research numbers.

  python -I scripts/smoke_test.py WORKDIR
"""
import csv
import json
import os
import shutil
import subprocess
import sys

import numpy as np
import torch
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'src'))
from zivo import losses  # noqa: E402
from zivo.axiom import flagship_loss as fl  # noqa: E402
from zivo.metrics import frc_mean  # noqa: E402
from zivo.model import SmallNAFNet  # noqa: E402

work = os.path.abspath(sys.argv[1])
py = sys.executable
res = []


def ok(cond, msg):
    print(('PASS ' if cond else 'FAIL ') + msg)
    res.append(bool(cond))


def run(script, *args):
    return subprocess.run([py, '-I', os.path.join(ROOT, 'scripts', script), *args],
                          capture_output=True, text=True)


# 1. FRC sanity
rng = np.random.default_rng(0)
img = rng.random((64, 64))
ok(abs(frc_mean(img, img) - 1) < 1e-6, 'FRC(identical)=1')
ok(abs(frc_mean(rng.random((64, 64)), rng.random((64, 64)))) < 0.1, 'FRC(independent)~0')

# 2. Loss weights: defaults read from FlagshipLoss; each leave-one-out changes only its own weight
dw = losses.flagship_default_weights()
ok(len(dw) == 12, f'FlagshipLoss has 12 default weights ({len(dw)})')
nolp = [t for t in losses.SINGLE_STAGE_TERMS if t != 'lpips']
full = losses.AblationLoss(nolp, curriculum=True, total_epochs=10)
bad = []
for drop in nolp:
    lo = losses.AblationLoss([t for t in nolp if t != drop], curriculum=True, total_epochs=10)
    for ep in (0, 9):
        full.set_epoch(ep)
        lo.set_epoch(ep)
        a, b = full.effective_weights(), lo.effective_weights()
        diff = [k for k in a if a[k] != b[k]]
        if diff != [drop]:
            bad.append((drop, ep, diff))
ok(not bad, f'each leave-one-out changes exactly its own weight (epochs 0, 9) {bad}')

# 3. LPIPS hard-fail when VGG is unavailable
real = fl.LPIPSLoss


class Dead(torch.nn.Module):
    _available = False


fl.LPIPSLoss = Dead
try:
    losses.AblationLoss(['charb', 'lpips'])
    ok(False, 'LPIPS unavailable must raise')
except RuntimeError:
    ok(True, 'LPIPS unavailable raises')
fl.LPIPSLoss = real

# 3b. Parity: wrapper total == FlagshipLoss total (LPIPS stubbed to 0 in both, single-stage path)


class Zero(torch.nn.Module):
    _available = False

    def forward(self, p, t):
        return torch.tensor(0.0)


fl.LPIPSLoss = Zero
ref = fl.FlagshipLoss(curriculum=True, total_epochs=10)
fl.LPIPSLoss = real
mine = losses.AblationLoss(nolp, curriculum=True, total_epochs=10)
g = torch.Generator().manual_seed(1)
p, t = torch.rand(2, 1, 64, 64, generator=g), torch.rand(2, 1, 64, 64, generator=g)
for ep in (0, 9):
    ref.set_epoch(ep)
    mine.set_epoch(ep)
    a, b = float(ref(p, t)[0]), float(mine(p, t)[0])
    ok(abs(a - b) < 1e-5 * max(1, abs(a)), f'parity with FlagshipLoss at epoch {ep}: {a:.6f} vs {b:.6f}')

# 4. Model shapes incl. odd sizes and upscale
for kw, s in (({}, 1), ({'upscale': 2}, 2)):
    y = SmallNAFNet(**kw)(torch.zeros(1, 1, 50, 70))
    ok(tuple(y.shape) == (1, 1, 50 * s, 70 * s), f'model {kw} shape {tuple(y.shape)}')
print('params SmallNAFNet default:', sum(p.numel() for p in SmallNAFNet().parameters()))

# 5. End-to-end on synthetic pairs: split -> train (overfit) -> evaluate
shutil.rmtree(work, ignore_errors=True)
data = os.path.join(work, 'data')
for s in ('gt', 'degraded'):
    os.makedirs(os.path.join(data, 'train', s))
yy, xx = np.mgrid[:64, :64]
for i in range(40):
    gt = (0.5 + 0.4 * np.sin(xx / (3 + i % 5)) * np.cos(yy / 4)).astype(np.float32)
    np.save(os.path.join(data, 'train', 'gt', f'{i:06d}.npy'), gt)
    np.save(os.path.join(data, 'train', 'degraded', f'{i:06d}.npy'),
            (gt + rng.normal(0, 0.1, gt.shape)).astype(np.float32))
np.save(os.path.join(data, 'train', 'gt', '000099.npy'), gt)  # unpaired on purpose
split = os.path.join(work, 'split.json')
r = run('make_split.py', data, 'train', split, '--val', '0.2', '--test', '0.2')
ok(r.returncode == 0, 'make_split runs ' + r.stderr[-300:])
sp = json.load(open(split))
ok(sp['meta']['unpaired_gt'] == ['000099'], 'unpaired file reported')
ok(not (set(sp['splits']['train']) & set(sp['splits']['test'])), 'train/test disjoint')
ok(run('make_split.py', data, 'train', split).returncode != 0, 'split file not overwritten')
cfg = {'name': 'smoke', 'runs_dir': os.path.join(work, 'runs'),
       'data': {'root': data, 'split_file': split, 'norm': {'offset': 0.0, 'scale': 1.0},
                'data_range': 1.0, 'patch': 32},
       'model': {'width': 8},
       'loss': {'terms': ['charb', 'ssim', 'edge'], 'curriculum': True},
       'train': {'epochs': 15, 'batch': 8, 'lr': 2e-3, 'device': 'cpu'}}
cp = os.path.join(work, 'smoke.yaml')
yaml.safe_dump(cfg, open(cp, 'w'))
r = run('train.py', cp, '--seed', '0')
ok(r.returncode == 0, 'train.py runs ' + r.stderr[-500:])
rundir = os.path.join(cfg['runs_dir'], 'smoke_s0')
rows = list(csv.DictReader(open(os.path.join(rundir, 'log.csv'))))
l0, l1 = float(rows[0]['loss']), float(rows[-1]['loss'])
ok(l1 < 0.7 * l0, f'training loss falls ({l0:.4f} -> {l1:.4f})')
r = run('evaluate.py', cp, '--split', 'val', '--run', rundir)
ok(r.returncode == 0, 'evaluate.py loads best.pt with weights_only=True ' + r.stderr[-300:])
r2 = run('evaluate.py', cp, '--split', 'val', '--identity')
ok(r2.returncode == 0, 'identity baseline runs ' + r2.stderr[-300:])
if r.returncode == 0 and r2.returncode == 0:
    m, b = json.loads(r.stdout)['psnr']['mean'], json.loads(r2.stdout)['psnr']['mean']
    ok(m > b, f'trained beats identity on synthetic val (plumbing only): {m:.2f} vs {b:.2f} dB')
ok(run('evaluate.py', cp, '--split', 'test', '--identity').returncode != 0, 'test split guarded')
print('ALL PASS' if all(res) else 'SOME FAILED')
sys.exit(0 if all(res) else 1)
