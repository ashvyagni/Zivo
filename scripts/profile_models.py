"""Parameters and MACs of the model configs compared in docs/articles/low-res-compute.md.

  python -I scripts/profile_models.py
MACs from torch FlopCounterMode (FLOPs / 2) on one 1x1x128x128 input; FFT ops are not counted.
"""
import os
import sys

import torch
from torch.utils.flop_counter import FlopCounterMode

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src'))
from zivo.arch import build  # noqa: E402

CONFIGS = [
    ('Axiom FlagshipNet', {'arch': 'axiom'}),
    ('NAFNet U-Net, upsample first, width 32', {'arch': 'smallnaf', 'width': 32, 'enc_blocks': [1, 1, 2],
                                                'mid_blocks': 2, 'dec_blocks': [1, 1, 1], 'upscale': 2}),
    ('Z-LR, width 32', {'arch': 'zlr', 'width': 32}),
    ('Z-LR, width 16', {'arch': 'zlr', 'width': 16, 'enc_blocks': [1, 1, 2], 'mid_blocks': 2, 'dec_blocks': [1, 1, 1]}),
]

if __name__ == '__main__':
    torch.manual_seed(0)
    print('| Model | Params | GMAC |\n|---|---|---|')
    for name, cfg in CONFIGS:
        net = build(cfg).eval()
        x = torch.rand(1, 1, 128, 128)
        with torch.no_grad(), FlopCounterMode(display=False) as fc:
            y = net(x)
        y = y[0] if isinstance(y, (tuple, list)) else y
        assert y.shape[-1] == 256, (name, y.shape)
        p = sum(t.numel() for t in net.parameters())
        print(f'| {name} | {p / 1e6:.2f} M | {fc.get_total_flops() / 2e9:.2f} |')
