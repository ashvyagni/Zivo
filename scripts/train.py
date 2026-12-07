"""Train one RQ1 run.  python -I scripts/train.py CONFIG.yaml --seed 0 [--terms charb,ssim] [--name X]

Writes runs/<name>_s<seed>/: config.json (resolved, with split hash and env), log.csv,
best.pt / last.pt (state_dict only), val_metrics.json.
"""
import argparse
import csv
import json
import os
import platform
import random
import sys
import time

import numpy as np
import torch
import yaml
from torch.utils.data import DataLoader

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'src'))
from zivo.data import PairedNpy  # noqa: E402
from zivo.losses import AblationLoss  # noqa: E402
from zivo.metrics import all_metrics  # noqa: E402
from zivo.arch import build  # noqa: E402
from zivo.axiom import flagship_loss as fl  # noqa: E402


def seed_all(s):
    random.seed(s)
    np.random.seed(s)
    torch.manual_seed(s)


@torch.no_grad()
def evaluate(model, loader, device, data_range):
    model.eval()
    rows = []
    for lq, gt, _ in loader:
        pred = model(lq.to(device)).cpu().numpy()
        for p, g in zip(pred[:, 0], gt.numpy()[:, 0]):
            rows.append(all_metrics(p, g, data_range))
    model.train()
    return {k: float(np.mean([r[k] for r in rows])) for k in rows[0]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('config')
    ap.add_argument('--seed', type=int, required=True)
    ap.add_argument('--terms', help='comma list; overrides config loss.terms')
    ap.add_argument('--name')
    a = ap.parse_args()
    cfg = yaml.safe_load(open(a.config))
    if a.terms:
        cfg['loss']['terms'] = a.terms.split(',')
    unset = [k for k, v in (('norm.offset', cfg['data']['norm']['offset']), ('norm.scale', cfg['data']['norm']['scale']),
                            ('data_range', cfg['data']['data_range'])) if v is None]
    if unset:
        sys.exit(f'config has unset {unset}; fill them from the train-split inventory first')
    name = f"{a.name or cfg['name']}_s{a.seed}"
    out = os.path.join(ROOT, cfg.get('runs_dir', 'runs'), name)
    os.makedirs(out, exist_ok=False)
    seed_all(a.seed)
    torch.use_deterministic_algorithms(cfg.get('deterministic', False), warn_only=True)

    split = json.load(open(os.path.join(ROOT, cfg['data']['split_file'])))
    d = cfg['data']
    sd = split['meta']['root_split_dir']
    tr = PairedNpy(os.path.join(ROOT, d['root']), sd, split['splits']['train'], d['norm'], patch=d.get('patch'), augment=True)
    va = PairedNpy(os.path.join(ROOT, d['root']), sd, split['splits']['val'], d['norm'])
    t = cfg['train']
    g = torch.Generator().manual_seed(a.seed)
    tl = DataLoader(tr, t['batch'], shuffle=True, drop_last=True, generator=g,
                    num_workers=t.get('workers', 0), worker_init_fn=_worker_seed)
    vl = DataLoader(va, t['batch'], shuffle=False)
    dev = torch.device(t.get('device') or ('cuda' if torch.cuda.is_available() else 'cpu'))

    model = build(cfg['model']).to(dev)
    L = cfg['loss']
    # recipe 'axiom_own' = Axiom's scripts/train_flagship.py: full FlagshipLoss on forward_two_stage (Z1_SPEC).
    two_stage = t.get('recipe', 'shared') == 'axiom_own'
    if two_stage:
        crit = fl.FlagshipLoss(curriculum=L.get('curriculum', True), total_epochs=t['epochs']).to(dev)
        if not crit.lpips_loss._available:
            raise RuntimeError('LPIPS (VGG16 weights) unavailable; refusing a silently zeroed term')
    else:
        crit = AblationLoss(L['terms'], curriculum=L.get('curriculum', True),
                            total_epochs=t['epochs'], weights=L.get('weights')).to(dev)
    accum = t.get('grad_accum', 1)
    opt = torch.optim.AdamW(model.parameters(), lr=t['lr'], weight_decay=t.get('wd', 0.0),
                            betas=tuple(t.get('betas', (0.9, 0.9))))
    if t.get('onecycle'):
        steps = (len(tl) + accum - 1) // accum * t['epochs']
        sched = torch.optim.lr_scheduler.OneCycleLR(opt, max_lr=t['lr'], total_steps=steps,
                                                    pct_start=t['onecycle']['warmup_epochs'] / t['epochs'],
                                                    anneal_strategy='cos', div_factor=10, final_div_factor=100)
    else:
        sched = torch.optim.lr_scheduler.CosineAnnealingLR(opt, t['epochs'], eta_min=t['lr'] * 0.01)
    ema = None
    if t.get('ema'):
        ema = torch.optim.swa_utils.AveragedModel(
            model, multi_avg_fn=torch.optim.swa_utils.get_ema_multi_avg_fn(t['ema']), use_buffers=True)

    resolved = dict(cfg, seed=a.seed, run=name, split_hash=split['hash'],
                    n_params=sum(p.numel() for p in model.parameters()),
                    env={'python': platform.python_version(), 'torch': torch.__version__,
                         'numpy': np.__version__, 'device': str(dev), 'argv': sys.argv})
    json.dump(resolved, open(os.path.join(out, 'config.json'), 'w'), indent=1)

    dr = float(d['data_range'])
    best = -1e9
    log = open(os.path.join(out, 'log.csv'), 'w', newline='')
    wr = None
    for ep in range(t['epochs']):
        crit.set_epoch(ep)
        t0, tot, n = time.time(), 0.0, 0
        opt.zero_grad(set_to_none=True)
        for i, (lq, gt, _) in enumerate(tl):
            lq, gt = lq.to(dev), gt.to(dev)
            if two_stage:
                den, hr, inters = model.forward_two_stage(lq)
                loss, parts = crit(hr, gt, den, lq, inters)
            else:
                loss, parts = crit(model(lq), gt)
            if not torch.isfinite(loss):
                raise FloatingPointError(f'non-finite loss at epoch {ep}: {parts}')
            (loss / accum).backward()
            if (i + 1) % accum == 0 or i + 1 == len(tl):
                torch.nn.utils.clip_grad_norm_(model.parameters(), t.get('clip', 1.0))
                opt.step()
                opt.zero_grad(set_to_none=True)
                if ema is not None:
                    ema.update_parameters(model)
                if t.get('onecycle'):
                    sched.step()
            tot, n = tot + float(loss.detach()), n + 1
        if not t.get('onecycle'):
            sched.step()
        w = crit._get_weights() if two_stage else crit.effective_weights()
        row = {'epoch': ep, 'loss': tot / max(n, 1), 'sec': round(time.time() - t0, 1),
               **{f'w_{k}': round(v, 4) for k, v in w.items()}}
        if (ep + 1) % t.get('eval_every', 1) == 0 or ep == t['epochs'] - 1:
            net = ema.module if ema is not None else model
            row.update({f'val_{k}': v for k, v in evaluate(net, vl, dev, dr).items()})
            if row['val_psnr'] > best:
                best = row['val_psnr']
                torch.save(net.state_dict(), os.path.join(out, 'best.pt'))
                json.dump(dict(row, selected_by='val_psnr'),
                          open(os.path.join(out, 'val_metrics.json'), 'w'), indent=1)
        if wr is None:
            keys = list(row) + [k for k in ('val_psnr', 'val_ssim', 'val_frc') if k not in row]
            wr = csv.DictWriter(log, fieldnames=keys)
            wr.writeheader()
        wr.writerow(row)
        log.flush()
        print(json.dumps(row), flush=True)
    torch.save((ema.module if ema is not None else model).state_dict(), os.path.join(out, 'last.pt'))


def _worker_seed(w):
    s = torch.initial_seed() % 2 ** 32
    random.seed(s)
    np.random.seed(s)


if __name__ == '__main__':
    main()
