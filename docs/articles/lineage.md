# From Model 1 to Axiom to ZIVO
*2026-12-07*

ZIVO is the third model in a series built for grayscale image restoration: denoising plus 2× super-resolution of 128×128 inputs.

| Model | Parameters | Design |
|---|---|---|
| Model 1 | ~13.5 M | 4-level U-Net (Conv-BN-ReLU), PixelShuffle ×2, global residual over a bilinear upsample; 2-term loss (L1 + Sobel) |
| Model 2 | ~3.85 M | Two-stage cascade: a NAFBlock denoiser, then an SR stage with an FFT magnitude branch and squeeze-excitation attention; 6-term loss |
| Axiom (FlagshipNet) | 12.42 M | Two-stage cascade with dual-sub-block NAFBlocks, a per-pixel noise-confidence map, 2-pass refinement, an FFT branch with magnitude gating, Strip Attention and ECA; 12-term curriculum loss; optional self-refinement at inference |

Axiom's design idea was to split the problem: remove the corruption first, then rebuild resolution, and give each stage tools for structure that semiconductor images have (periodic patterns, horizontal and vertical lines).

What Axiom left open:
- **It was never trained to a reported result,** so none of its 12 loss terms or extra modules has a measured benefit yet. ZIVO's first job is to train Axiom fairly, with its own recipe and with a shared one, so that "beating Axiom" means something.
- **It is single-domain.** Its augmentations and modules target one kind of image.
- **Cost:** 18 GMAC per 128×128 image (measured with PyTorch FlopCounterMode, FFT not counted).

ZIVO keeps the cascade idea and the habit of naming a reason for every component. It adds two rules: every component must show a measured gain in an ablation, and the model must work across instruments, not one dataset.
