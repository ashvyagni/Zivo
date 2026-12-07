"""RQ1 wrapper around Axiom's FlagshipLoss terms (src/zivo/axiom, verbatim).

Only active terms are computed, so a dropped term cannot leak NaN gradients
via 0 * NaN. Curriculum and eps annealing reuse FlagshipLoss's own methods.
noise_consist and deep_sup need a two-stage model and are not ablatable on a
single-stage backbone; asking for them is an error.
"""
import torch.nn as nn

from .axiom import flagship_loss as fl

SINGLE_STAGE_TERMS = ['charb', 'ssim', 'ms_ssim', 'fft_mag', 'fft_phase', 'freq_band',
                      'wavelet', 'edge', 'range', 'lpips']


def flagship_default_weights():
    # Read FlagshipLoss's own defaults; LPIPS stubbed so no VGG download is needed for this.
    real = fl.LPIPSLoss
    fl.LPIPSLoss = nn.Identity
    try:
        return dict(fl.FlagshipLoss(curriculum=False).w)
    finally:
        fl.LPIPSLoss = real


class AblationLoss(nn.Module):
    def __init__(self, terms, curriculum=True, total_epochs=200, weights=None):
        super().__init__()
        bad = set(terms) - set(SINGLE_STAGE_TERMS)
        if bad or not terms:
            raise ValueError(f'bad term list {terms}; allowed {SINGLE_STAGE_TERMS}')
        self.terms = list(terms)
        w = weights or {}
        self.w = {k: float(w.get(k, d)) for k, d in flagship_default_weights().items()}
        self.curriculum = curriculum
        self.total_epochs = total_epochs
        self.current_epoch = 0
        # Attribute names match FlagshipLoss so its set_epoch/_get_weights run unchanged.
        self.charb = fl.CharbonnierLoss(eps=1e-3)
        self.deep_sup = fl.DeepSupervisionLoss(fl.CharbonnierLoss(eps=1e-3))
        self.ssim = fl.DifferentiableSSIM()
        self.ms_ssim = fl.MultiScaleSSIM()
        self.fft_mag = fl.FFTMagnitudeLoss()
        self.fft_phase = fl.FFTPhaseLoss()
        self.freq_band = fl.FFTFreqBandLoss()
        self.wavelet = fl.WaveletLoss()
        self.edge = fl.SobelEdgeLoss()
        self.range_pen = fl.RangePenalty()
        if 'lpips' in self.terms:
            self.lpips_loss = fl.LPIPSLoss()
            if not self.lpips_loss._available:
                raise RuntimeError('LPIPS (VGG16 weights) unavailable; refusing a silently zeroed term')

    def set_epoch(self, epoch):
        fl.FlagshipLoss.set_epoch(self, epoch)

    def effective_weights(self):
        w = fl.FlagshipLoss._get_weights(self)
        return {k: (w[k] if k in self.terms else 0.0) for k in SINGLE_STAGE_TERMS}

    def forward(self, pred, target):
        w = self.effective_weights()
        fn = {
            'charb': lambda: self.charb(pred, target),
            'ssim': lambda: 1.0 - self.ssim(pred, target),
            'ms_ssim': lambda: self.ms_ssim(pred, target),
            'fft_mag': lambda: self.fft_mag(pred, target),
            'fft_phase': lambda: self.fft_phase(pred, target),
            'freq_band': lambda: self.freq_band(pred, target),
            'wavelet': lambda: self.wavelet(pred, target),
            'edge': lambda: self.edge(pred, target),
            'range': lambda: self.range_pen(pred),
            'lpips': lambda: self.lpips_loss(pred, target),
        }
        parts = {k: fn[k]() for k in self.terms}
        total = sum(w[k] * v for k, v in parts.items())
        return total, {k: float(v.detach()) for k, v in parts.items()}
