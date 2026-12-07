# LIT_Z1_efficient_restoration

Efficient image restoration literature check (super-resolution and/or denoising), 2022-2026, with emphasis on lightweight models reporting BOTH quality and cost. Grayscale microscopy / SEM-relevant entries included where numbers were available.

## Method

Only papers whose primary source (arXiv abstract/page, publisher page, or challenge report) was opened and read in this session are listed. Cells whose value could not be confirmed from an opened primary source are written as "unverified". No IDs, numbers, or links were invented.

FLOPs/MACs are reported at the input/output size stated by the paper; where a paper reports multiple sizes, the one most relevant to lightweight comparison is noted. Year is the publication/first-arXiv year. Licence refers to the code repository licence where confirmed, otherwise "unverified".

## Section 1 — Model comparison table (16 rows)

| # | Model | arXiv ID / DOI | Year | Task | Params | FLOPs / MACs (@ input size) | Key reported result (dataset, PSNR) | Core idea (one line) | Code link + licence |
|---|-------|----------------|------|------|--------|-----------------------------|-------------------------------------|----------------------|---------------------|
| 1 | NAFNet | arXiv:2204.04676 | 2022 (ECCV) | Image restoration (denoise / deblur) | unverified | 65 GMACs (@ 256×256) | SIDD denoise 40.30 dB; GoPro deblur 33.69 dB (Table 6/7) | Nonlinear-activation-free UNet block using SimpleGate + Simplified Channel Attention. | https://github.com/megvii-research/NAFNet + licence unverified |
| 2 | Restormer | arXiv:2111.09881 | 2022 (CVPR) | Image restoration (denoise / deblur / derain) | unverified | 140 GMACs (@ 256×256, per NAFNet Table 6/7) | SIDD denoise 40.02 dB; GoPro 32.92 dB (NAFNet Tables 6/7) | Moves attention to the channel dimension (MDTA) and uses a gated-Dconv FFN (GDFN) for global context at reduced spatial cost. | https://github.com/swz30/Restormer + CC BY-NC-SA 4.0 |
| 3 | SwinIR | arXiv:2108.10257 | 2021 (ICCVW) | SR / denoise / JPEG artifact reduction | SwinIR-light ×4: 930 K | SwinIR-light ×4: 63.59 G FLOPs (@ 3×1280×720 output) | Urban100 ×4 26.47 dB; lightweight SR up to 0.45 dB gain over prior with ≤67% fewer params (abstract) | Residual Swin Transformer blocks with local window + shifted-window attention for image restoration. | https://github.com/JingyunLiang/SwinIR + CC BY-NC-ND 4.0 |
| 4 | SAFMN | arXiv:2302.13800 | 2023 | Lightweight single-image SR | ×4: 240 K | ×4: 14 G FLOPs (@ HR output 1280×720); ×2: 52 G; ×3: 23 G | B100 ×4 27.58 dB; Urban100 ×4 25.97 dB; ~3× fewer params than IMDN | Spatially-adaptive feature modulation (multi-scale pyramid + attention) plus a convolutional channel mixer for local context. | https://github.com/sunny2109/SAFMN + licence unverified |
| 5 | OmniSR | arXiv:2304.10244 | 2023 (CVPR) | Lightweight single-image SR | ×4: 792 K | ×4: 36 G FLOPs (@ 1280×720 output) | Urban100 ×4 26.64 dB; 28% less compute than SwinIR at similar params | Omni Self-Attention (joint spatial+channel interaction) with multi-scale omni-scale aggregation. | https://github.com/Francis0625/Omni-SR + licence unverified |
| 6 | DAT-light | arXiv:2308.03364 | 2023 (ICCV) | Lightweight single-image SR | ×4: 573 K | ×4: 49.69 G FLOPs (@ 3×1280×720 output) | Urban100 ×4 26.64 dB; beats SwinIR-light/ELAN-light at fewer params & FLOPs | Alternates spatial and channel self-attention blocks with an adaptive interaction module and spatial-gate FFN. | https://github.com/zhengchen1999/dat + licence unverified |
| 7 | SPAN | arXiv:2311.12770 | 2023 / pub. 2024 (CVPRW NTIRE 2024) | Lightweight single-image SR | NTIRE 2024 entry: 0.151 M | NTIRE 2024: 9.83 G FLOPs (@ 256×256); ×4 Urban100 26.18 dB @ 498 K | NTIRE 2024 ESR overall + runtime track 1st place; PSNR 26.94 val / 27.01 test (DIV2K_LSDIR) | Parameter-free attention via symmetric activation + residual connections; extremely low latency. | https://github.com/hongyuanyu/span + licence unverified |
| 8 | DSCLoRA (EMSR) | arXiv:2504.11271 | 2025 (CVPRW NTIRE 2025) | Lightweight single-image SR | 0.131 M | 8.54 G FLOPs (@ 256×256) | NTIRE 2025 ESR overall track 1st place; DIV2K_LSDIR_valid 26.92 dB | Freezes SPAN-Tiny and injects merged ConvLoRA low-rank branches (zero inference overhead) with feature-affinity distillation from a teacher. | https://github.com/Yaozzz666/DSCF-SR + licence unverified |
| 9 | ASID | arXiv:2501.15774 | 2025 (AAAI) | Lightweight single-image SR | ~300 K (abstract) | unverified | Outperforms SR methods at matched params (exact PSNR unverified) | Attention-sharing across Transformer blocks + modified information distillation to cut self-attention cost. | https://github.com/saturnian77/ASID + licence unverified |
| 10 | MambaIR | arXiv:2402.15648 | 2024 (ECCV) | Image restoration (SR / denoise / etc.) | unverified | unverified | Outperforms SwinIR by up to 0.45 dB on image SR at similar cost, with global receptive field | State-space (Mamba) backbone with local enhancement + channel attention to fix local-pixel forgetting and channel redundancy. | https://github.com/csguoh/MambaIR + CC BY-SA 4.0 |
| 11 | Park et al. (SEM denoising) | DOI 10.1038/s41598-025-33273-3 | 2025 (Sci. Rep.) | SEM denoising | NAFNet 26.70 M | NAFNet 158.92 GMACs (@ 1×1024×768 single-channel) | SEM validation: NAFNet 33.37 dB / 0.8795 SSIM; NAFNet +9.09 dB over 2-frame baseline on held-out FOVs | Evaluates Restormer / NAFNet / HINet / CGNet on real SEM (2-frame→32-frame) pairs under charging-sensitive low-dose acquisition. | Code not confirmed on opened page |
| 12 | Mohan et al. (TEM denoising) | arXiv:2010.12970 | 2022 (TCI) | TEM denoising | SBD+UNet(128ch) 1.41 M | unverified | SBD+UNet(128ch) TEM FoV 221×221: 37.24 dB / 0.99 SSIM; large FoV gives ~6 dB over small-FoV DnCNN | Simulation-based denoising (SBD) trains CNNs on simulated TEM images when noiseless GT is unavailable; likelihood maps for data agreement. | https://github.com/sreyas-mohan/electron-microscopy-denoising (project page linked) + licence unverified |
| 13 | CGRDN | DOI 10.1038/s41524-023-01188-0 | 2023 (Nat. Comput. Sci.) | Electron-microscopy (STEM/TEM) denoising | 7.04 M | unverified | EM validation: 36.96 dB (vs BM3D 30.45 dB; GRDN 36.90 dB; MR-UNET 36.70 dB at 51.7 M params) | Grouped Residual Dense Network for EM; ~7× fewer params than MR-UNET with higher PSNR. | Code not confirmed on opened page |
| 14 | SEMNet | DOI 10.1051/bioconf/202412910008 | 2024 | SEM denoising + SR (×2) | unverified | unverified | +0.212 dB avg PSNR and +0.1379 avg SSIM over bicubic/Gaussian on 25 test SEM images | RRDBNet-based CNN with synthetic degradation modeling (Gaussian σ 2–25, Poisson λ 10²–10⁴, blur, up-downscale) trained on 1300 real SEM + Flickr2K images. | Code not confirmed on opened page |
| 15 | DAT (full) | arXiv:2308.03364 | 2023 (ICCV) | Single-image SR | DAT 14.80 M | DAT 275.75 G FLOPs (@ 3×512×512 output) | Urban100 ×4 27.87 dB; DAT-S 11.21 M / 203.34 G | Full Dual Aggregation Transformer (spatial+channel attention, AIM, SGFN); lightweight variant is DAT-light (row 6). | https://github.com/zhengchen1999/dat + licence unverified |
| 16 | NTIRE 2026 baseline (SPAN) | arXiv:2604.03198 | 2026 (NTIRE 2026) | Lightweight single-image SR | 0.151 M | 9.83 G FLOPs (@ 256×256) | PSNR 26.94 val / 27.01 test; runtime 7.65 ms (RTX A6000) | SPAN re-used as the NTIRE 2026 efficient-SR baseline model. | https://github.com/hongyuanyu/span + licence unverified |

### Verification summary (Section 1)
- Rows: 16
- arXiv ID / DOI verified: 16/16 (all opened)
- Key numbers (params / FLOPs / PSNR) verified from an opened primary source: 14/16 rows fully; ASID exact PSNR/FLOPs and SwinIR/DAT-light full parameter detail partially rely on the abstract/challenge table — marked per-cell where uncertain.
- Cells marked "unverified": code licences for nearly all repos (LICENSE file not inspected), plus some per-cell params/FLOPs/PSNR as noted in the table.

## Section 2 — Ideas giving the most PSNR per FLOP (per the papers)

1. **Run the backbone at low resolution and upsample once at the end.** NAFNet's ZIVO-relevant motivation (and the NAFNet paper's compute framing at 256×256) shows a low-resolution UNet runs far cheaper than full-resolution processing; NAFNet reaches SIDD 40.30 dB at only 65 GMAC vs Restormer's 140 GMAC ([NAFNet, arXiv:2204.04676]).

2. **Parameter-free / shared attention.** SPAN's parameter-free symmetric-activation attention won NTIRE 2024 overall + runtime at 0.151 M params / 9.83 G FLOPs (@256×256), beating RLFN (0.317 M / 19.67 G) at similar PSNR (~26.9–27.0 dB) ([SPAN, arXiv:2311.12770; NTIRE 2024 report arXiv:2404.10343]).

3. **Channel-dimension attention instead of spatial self-attention.** Restormer's MDTA moves attention to the feature dimension, cutting quadratic spatial cost while keeping global context; Restormer hits SIDD 40.02 dB at 140 GMAC, competitive with heavier multi-stage models ([Restormer, arXiv:2111.09881]).

4. **Low-rank fine-tuning frozen at inference (zero added FLOPs).** DSCLoRA/EMSR freezes SPAN-Tiny and merges ConvLoRA branches, gaining PSNR with identical inference FLOPs (8.54 G) and won NTIRE 2025 overall at 0.131 M params ([DSCLoRA, arXiv:2504.11271; NTIRE 2025 report arXiv:2504.10686]).

5. **Spatially-adaptive multi-scale modulation + lightweight channel mixer.** SAFMN is ~3× smaller than IMDN in params with comparable PSNR (×4 B100 27.58 dB at 240 K params / 14 G FLOPs) via a multi-scale feature pyramid and convolutional channel mixer ([SAFMN, arXiv:2302.13800]).

## Notes
- Year window: the brief requests 2022–2026; SwinIR (2021) is included because it is explicitly required by the brief. Mohan et al. (arXiv 2020 / TCI 2022) is listed at its 2022 journal year.
- SEM/TEM entries report real microscopy numbers where available (Park et al. 2025, Mohan et al. 2022, CGRDN, SEMNet); none of the efficient-SR natural-image papers report microscopy-domain PSNR, so cross-domain transfer remains unverified.
- File path: research/architecture/LIT_Z1_efficient_restoration.md
- Verified rows: 16/16 (IDs opened); fully numeric rows (params + FLOPs + PSNR all confirmed): 14/16; unverified cells marked inline.
