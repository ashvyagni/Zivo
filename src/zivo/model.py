"""Fixed small NAFNet-style U-Net for RQ1 (same-resolution, global residual).

Built from Axiom's NAFBlock (verbatim copy). Layout follows the NAFNet paper's
U-Net (Chen et al. 2022, arXiv 2204.04676): stride-2 conv down, 1x1 conv +
PixelShuffle up, additive skips. If GT is larger than the input, the input is
bicubic-upsampled first (config `upscale`) so the backbone stays identical.
"""
import torch.nn as nn
import torch.nn.functional as F

from .axiom.nafnet_blocks import NAFBlock


class SmallNAFNet(nn.Module):
    def __init__(self, in_ch=1, width=16, enc_blocks=(1, 1, 2), mid_blocks=2,
                 dec_blocks=(1, 1, 1), upscale=1):
        super().__init__()
        self.upscale = upscale
        self.intro = nn.Conv2d(in_ch, width, 3, 1, 1)
        self.ending = nn.Conv2d(width, in_ch, 3, 1, 1)
        self.encoders, self.downs = nn.ModuleList(), nn.ModuleList()
        ch = width
        for n in enc_blocks:
            self.encoders.append(nn.Sequential(*[NAFBlock(ch) for _ in range(n)]))
            self.downs.append(nn.Conv2d(ch, ch * 2, 2, 2))
            ch *= 2
        self.middle = nn.Sequential(*[NAFBlock(ch) for _ in range(mid_blocks)])
        self.ups, self.decoders = nn.ModuleList(), nn.ModuleList()
        for n in dec_blocks:
            self.ups.append(nn.Sequential(nn.Conv2d(ch, ch * 2, 1, bias=False), nn.PixelShuffle(2)))
            ch //= 2
            self.decoders.append(nn.Sequential(*[NAFBlock(ch) for _ in range(n)]))
        self.pad_to = 2 ** len(enc_blocks)

    def forward(self, x):
        if self.upscale != 1:
            x = F.interpolate(x, scale_factor=self.upscale, mode='bicubic', align_corners=False)
        h, w = x.shape[-2:]
        ph, pw = (-h) % self.pad_to, (-w) % self.pad_to
        inp = F.pad(x, (0, pw, 0, ph), mode='reflect') if (ph or pw) else x
        y = self.intro(inp)
        skips = []
        for enc, down in zip(self.encoders, self.downs):
            y = enc(y)
            skips.append(y)
            y = down(y)
        y = self.middle(y)
        for up, dec, skip in zip(self.ups, self.decoders, reversed(skips)):
            y = dec(up(y) + skip)
        y = self.ending(y) + inp
        return y[..., :h, :w]
