"""Model builder for Z1 (research/experiments/Z1_SPEC.md). `arch` absent = RQ1's SmallNAFNet."""


def build(cfg):
    cfg = dict(cfg)
    arch = cfg.pop('arch', 'smallnaf')
    if arch == 'smallnaf':
        from ..model import SmallNAFNet
        return SmallNAFNet(**cfg)
    if arch == 'zlr':
        from .z_lr import ZLR
        return ZLR(**cfg)
    if arch == 'axiom':
        from ..axiom.flagship import FlagshipNet
        return FlagshipNet(**cfg)
    raise ValueError(f'unknown arch {arch}')
