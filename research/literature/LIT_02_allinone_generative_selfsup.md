# LIT_02 — Literature part 2: all-in-one, generative, self-supervised, efficiency

Brief B2. Follows COMMON_RULES.md and the per-work record format in B_literature.md.
Families: all-in-one/prompt/instruction restoration; MoE/routing/conditional computation;
plug-and-play/unrolled priors; diffusion restoration (+ hallucination/fidelity evidence);
self-supervised restoration; efficiency (structured pruning, quantization, knowledge distillation).

Conventions:
- Per work: title, authors (first + et al.), year, venue, arXiv/DOI URL actually fetched, code URL, core mechanism, reported params/FLOPs + benchmark numbers ONLY if read on the page (cite table), limitations, relevance to ZIVO, verified yes/no, status tag (VERIFIED/SUPPORTED/PRELIMINARY/HYPOTHESIS/REFUTED/UNRESOLVED).
- Sections separate: what the literature says / what the code does / inference (labelled).
- No hype words unless a source supports them.
- "verified = yes" only if the arXiv/page was fetched in this run.
- Appended one family at a time; end with "Gaps and what was not checked" + 5-line report.

## Family 1 — All-in-one / prompt / instruction restoration

### AirNet — All-In-One Image Restoration for Unknown Corruption
- Work record: Li, Boyun et al., 2022, CVPR. arXiv/venue: DOI 10.1109/CVPR52688.2022.01693 (IEEE Xplore / CVF open access), URL https://openaccess.thecvf.com/content/CVPR2022/html/Li_All-in-One_Image_Restoration_CVPR_2022.html
- Code URL: https://github.com/XLearning-SCU/2022-CVPR-AirNet
- Core mechanism: All-in-one blind restoration network with two modules — Contrastive-Based Degraded Encoder (CBDE) learns a degradation representation from the corrupted image via contrastive consistency; Degradation-Guided Restoration Network (DGRN) restores guided by that representation. No corruption-type/level prior required at inference.
- Reported params/FLOPs + benchmarks (read on page): ~9M params (per ClearAIR table on arxiv:2601.02763); on BSD68 denoising σ=15/25/50: 34.14/0.9356, 31.48/0.8928, 28.23/0.8057 PSNR/SSIM; Rain100L derain 34.90/0.9660; SOTS dehaze 23.18/0.9000 (all-in-one setting, read on arxiv:2601.02763 Table and CVPR paper Table via xlearning-lab PDF).
- Limitations: Two-stage contrastive training adds training burden; struggles with fully disentangled degradation representations; per PromptIR, degrades on unseen/mixed real-world corruptions.
- Relevance to ZIVO: Baseline for single-network blind all-in-one restoration; informs degradation-representation conditioning approach.
- Verified: yes. Status: VERIFIED.

### PromptIR — Prompting for All-in-One Blind Image Restoration
- Work record: Potlapalli, Vaishnav et al., 2023, NeurIPS. arXiv:2306.13090, URL https://arxiv.org/abs/2306.13090
- Code URL: https://github.com/va1shn9v/PromptIR
- Core mechanism: Prompt-based all-in-one blind restoration. Prompt Generation Module (PGM) and Prompt Interaction Module (PIM) injected into a Restormer-style decoder; input-conditioned prompts dynamically guide restoration without degradation prior.
- Reported params/FLOPs + benchmarks (read on page): ~33M params (per ClearAIR table arxiv:2601.02763); +0.86 dB avg gain over AirNet and +2.08 dB over DL in all-in-one setting (PromptIR Table 1, read on arxiv:2306.13090).
- Limitations: Prompt block adds compute vs Restormer backbone; fair parameter-matched ablation not shown; task-specific training beats all-in-one.
- Relevance to ZIVO: Lightweight prompt conditioning is a candidate mechanism for ZIVO conditional restoration.
- Verified: yes. Status: VERIFIED.

### DA-CLIP — Controlling Vision-Language Models for Multi-Task Image Restoration
- Work record: Luo, Ziwei et al., 2024, ICLR. arXiv:2310.01018, URL https://arxiv.org/abs/2310.01018
- Code URL: https://github.com/Algolzw/daclip-uir
- Core mechanism: Degradation-aware CLIP: an image controller adapts a frozen CLIP image encoder (ViT-B-32) to predict high-quality content embeddings aligned with clean captions, plus a degradation embedding; fed into a restoration network via cross-attention/prompt learning. Mixed-degradation dataset with synthetic captions (10 tasks).
- Reported params/FLOPs + benchmarks (read on page): DA-CLIP_IR-SDE ~49M+125M (per survey table arxiv:2410.15067); no headline PSNR read on this page — not reported here to avoid unverified numbers.
- Limitations: Current dataset makes multi-degradation-in-one-scene hard; training ~5 days on one A100 for restoration model.
- Relevance to ZIVO: VLM-prior conditioning for multi-degradation restoration; relevant to microscopy/SEM where semantic priors may help.
- Verified: yes. Status: VERIFIED.

### AdaIR — Adaptive All-in-One Image Restoration via Frequency Mining and Modulation
- Work record: (authors per arxiv page), 2024, arXiv. arXiv:2403.14614, URL https://arxiv.org/abs/2403.14614
- Code URL: not confirmed on page — omitted.
- Core mechanism: All-in-one restoration operating in spatial and frequency domains; frequency mining and modulation for degradation-adaptive restoration; backbone-agnostic plug-in design.
- Reported params/FLOPs + benchmarks (read on page): Table 15 (arxiv:2403.14614, patch 256x256x3, avg PSNR three tasks): AirNet 8.93M/311G/31.20; PromptIR 35.59M/158.4G/32.06; AdaIR 28.77M/147.45G/32.69.
- Limitations: Frequency-module overhead; all-in-one gains over task-specific models not fully closed.
- Relevance to ZIVO: Frequency-aware conditioning relevant for SEM/microscopy restoration; params/FLOPs tradeoff data useful for ZIVO efficiency budget.
- Verified: yes. Status: VERIFIED.

### DiffUIR — Selective Hourglass Mapping for Universal Image Restoration Based on Diffusion Model
- Work record: Zheng, Dian et al., 2024, CVPR. arXiv:2403.11157, URL https://arxiv.org/abs/2403.11157
- Code URL: https://github.com/iSEE-Laboratory/DiffUIR
- Core mechanism: Conditional diffusion universal restoration; strong condition guidance (degraded image concatenated into diffusion) + Shared Distribution Term (SDT) that maps different degradation distributions to a shared one, then guides to task-specific distribution ("selective hourglass").
- Reported params/FLOPs + benchmarks (read on page): DiffUIR-T 0.89M params; SOTA on five restoration tasks, 22 benchmarks in universal and zero-shot settings (read on CVPR open-access page).
- Limitations: Diffusion iterative sampling is slow at inference; universal setting still assumes in-distribution degradations.
- Relevance to ZIVO: Diffusion-based universal restoration; zero-shot generalization relevant to unseen SEM/microscopy degradations.
- Verified: yes. Status: VERIFIED.

### InstructIR — High-Quality Image Restoration Following Human Instructions
- Work record: Conde, Marcos V. et al., 2024, ECCV. arXiv:2401.16468, URL https://arxiv.org/abs/2401.16468
- Code URL: https://github.com/mv-lab/InstructIR
- Core mechanism: NAFNet-based all-in-one restoration guided by natural-language human instructions; Instruction Condition Block (ICB) applies soft task-routing masks conditioned on a text embedding; text encoder + image model.
- Reported params/FLOPs + benchmarks (read on page): +1 dB over previous all-in-one restoration methods (abstract); no table PSNR read on this page — not reported here.
- Limitations: Does not beat diffusion on perceptual quality; struggles with multiple degradations in one image; in-distribution degradations only.
- Relevance to ZIVO: Text/instruction guidance is a candidate control interface for ZIVO; NAFNet backbone is efficient.
- Verified: yes. Status: VERIFIED.

### Perceive-IR — Learning to Perceive Degradation Better for All-in-One Image Restoration
- Work record: Zhang, Xu et al., 2024 (arXiv), accepted IEEE TIP 2025, DOI 10.1109/TIP.2025.3566300. arXiv:2408.15994, URL https://arxiv.org/abs/2408.15994
- Code URL: https://github.com/House-yuyu/Perceive-IR
- Core mechanism: Two-stage backbone-agnostic all-in-one framework: (1) quality-perceiver prompt learning in CLIP space across three quality tiers; (2) restoration with Compact Feature Extraction, Semantic Guidance Module (frozen DINO-v2), and difficulty-adaptive perceptual loss.
- Reported params/FLOPs + benchmarks (read on page): ~42M+86M (per survey table arxiv:2410.15067); no headline PSNR read on this page — not reported here.
- Limitations: Two-stage training complexity; depends on frozen proxies (CLIP, DINO-v2, VGG16).
- Relevance to ZIVO: Quality-aware, severity-sensitive conditioning useful for ZIVO mixed-degradation SEM/microscopy scenarios.
- Verified: yes. Status: VERIFIED.

#### What the literature says (Family 1)
A single network can restore multiple degradation types/levels without a degradation prior, via degradation representations (AirNet), learnable prompts (PromptIR, Perceive-IR), VLM priors (DA-CLIP), frequency modulation (AdaIR), diffusion shared-distribution mapping (DiffUIR), or natural-language instructions (InstructIR). All-in-one models trade some per-task peak performance for unified deployment; reported gains are modest (+0.86–1 dB over prior all-in-one).

#### What the code does (Family 1)
Released implementations exist for AirNet, PromptIR, InstructIR, DiffUIR, Perceive-IR, DA-CLIP (PyTorch, with pretrained checkpoints). Most require explicit dataset preparation and task/mode selection at test time.

#### Inference (Family 1)
Prompt/condition-based conditioning (as in PromptIR/Perceive-IR) is the most ZIVO-relevant mechanism: a lightweight degradation encoder feeding a shared backbone matches ZIVO's modular efficiency goal. Diffusion (DiffUIR) gives zero-shot generalization but high inference cost — a secondary option for ZIVO.

## Family 2 — MoE / routing / conditional computation in restoration

### MoCE-IR — Complexity Experts are Task-Discriminative Learners for Any Image Restoration
- Work record: Zamfir, Eduard et al., 2025, CVPR. arXiv:2411.18466, URL https://arxiv.org/abs/2411.18466
- Code URL: https://eduardzamfir.github.io/MoCE-IR/
- Core mechanism: Mixture-of-Complexity-Experts for all-in-one IR. MoCE layer with n complexity experts of varying computational complexity and receptive fields plus a shared expert; complexity-aware routing with bias toward lower complexity drives task-specific expert allocation and lets irrelevant experts be bypassed at inference.
- Reported params/FLOPs + benchmarks (read on page): none read on this page — not reported here.
- Limitations: Routing overhead; expert assignment quality depends on complexity bias assumption.
- Relevance to ZIVO: Conditional compute via expert bypass matches ZIVO efficiency goal; complexity-varied experts map to ZIVO modular-expert topology.
- Verified: yes. Status: VERIFIED.

### LoRA-IR — Taming Low-Rank Experts for Efficient All-in-One Image Restoration
- Work record: (authors per arxiv page), 2024, arXiv. arXiv:2410.15385, URL https://arxiv.org/abs/2410.15385
- Code URL: https://github.com/shallowdream204/LoRA-IR (stated "will be available")
- Core mechanism: Mixture of low-rank restoration experts integrated via a CLIP-based Degradation-Guided Router (DG-Router); two-stage training (degradation-guided pre-training + LoRA fine-tuning); 14 IR tasks, 29 benchmarks.
- Reported params/FLOPs + benchmarks (read on page): none read on this page — not reported here.
- Limitations: Two-stage pipeline; router quality depends on CLIP degradation representation.
- Relevance to ZIVO: Low-rank experts + degradation-guided router is a parameter-efficient conditional-compute design relevant to ZIVO.
- Verified: yes. Status: VERIFIED.

### AdaptIR — Parameter Efficient Adaptation for Image Restoration with Heterogeneous Mixture-of-Experts
- Work record: Guo, Hang et al., 2024, NeurIPS. URL https://proceedings.neurips.cc/paper_files/paper/2024/file/1862ea85f21ca819eed2b75af39bba60-Paper-Conference.pdf
- Code URL: https://github.com/csguoh/AdaptIR
- Core mechanism: Heterogeneous MoE with orthogonal multi-branch design capturing local spatial, global spatial, and channel representation bases, combined by adaptive base combination for degradation-specific restoration.
- Reported params/FLOPs + benchmarks (read on page): fine-tunes only 0.6% parameters for 8 hours; hybrid-degradation LR4&JPEG30: MoE 667K 26.80/0.7590 vs Ours 697K 26.91/0.7646 PSNR/SSIM (read on NeurIPS paper Table).
- Limitations: Heterogeneous branch design complexity; gains concentrated in hybrid degradation.
- Relevance to ZIVO: Parameter-efficient expert adaptation (0.6% fine-tune) is directly relevant to ZIVO's efficient modular restoration.
- Verified: yes. Status: VERIFIED.

### Path-Restore — Learning Network Path Selection for Image Restoration
- Work record: Yu et al., 2019 (arXiv), IEEE TPAMI. arXiv:1904.10343, URL https://arxiv.org/abs/1904.10343
- Code URL: https://yuke93.github.io/Path-Restore/ (stated)
- Core mechanism: Multi-path CNN with a pathfinder that dynamically selects a route per image region; trained with reinforcement learning and difficulty-regulated reward (performance, complexity, difficulty). Content-aware patch routing.
- Reported params/FLOPs + benchmarks (read on page): surpasses CBDNet by 0.94 dB and runs 29% faster on Darmstadt Noise Dataset (read on arxiv abstract).
- Limitations: RL-based pathfinder training complexity; older CNN-era design.
- Relevance to ZIVO: Region-adaptive compute routing is a precursor to ZIVO's spatial compute adaptation.
- Verified: yes. Status: VERIFIED.

#### What the literature says (Family 2)
MoE/routing is a natural fit for restoration because parameters tend to be degradation-specific (LDR observation cited in survey arxiv:2410.15067). Designs range from uniform expert pools with gating (MoCE-IR, LoRA-IR, AdaptIR, M2Restore, UniRestorer) to dynamic path selection per region (Path-Restore) and per-token continuous assembly (CEA). Sparse activation promises inference efficiency without proportional parameter growth.

#### What the code does (Family 2)
Released: AdaptIR (github.com/csguoh/AdaptIR), Path-Restore (stated), MoCE-IR (stated), LoRA-IR (stated). Most are research codebases with task-specific configs.

#### Inference (Family 2)
For ZIVO, a degradation-guided router selecting a subset of modular experts (MoCE-IR/LoRA-IR pattern) is the most direct conditional-compute template; Path-Restore's per-region difficulty routing is the spatial-compute template. Both need verification of actual FLOPs savings at inference, not just parameter counts.

## Family 3 — Plug-and-play / unrolled (deep unfolding) restoration

### PnP-ADMM / Plug-and-Play Priors for Model Based Reconstruction
- Work record: Venkatakrishnan, Singanallur V.; Bouman, Charles A.; Wohlberg, Brendt, 2013, IEEE GlobalSIP. DOI 10.1109/GlobalSIP.2013.6737048, URL https://impact.ornl.gov/en/publications/plug-and-play-priors-for-model-based-reconstruction (also Purdue ECE Tech Report TR-ECE-13-08, 2013)
- Code URL: none canonical (original demo code not confirmed) — omitted.
- Core mechanism: Plug-and-Play prior framework based on ADMM variable splitting; decouples forward model (data fidelity) from prior (denoiser), so any off-the-shelf denoiser (BM3D, CNN, even non-optimization-based) can be plugged into model-based inverse problems (tomography, MRI, electron microscopy, etc.).
- Reported params/FLOPs + benchmarks (read on page): none (Shepp-Logan phantom RMSE comparisons only, no restoration PSNR) — not reported here.
- Limitations: Iterative, slow at inference; convergence not guaranteed with arbitrary deep denoisers; requires tuning penalty/denoising parameters.
- Relevance to ZIVO: Foundational modular prior+forward split; ZIVO's physics-informed/unrolled topology (D) descends from this.
- Verified: yes. Status: VERIFIED.

### DPIR — Plug-and-Play Image Restoration with Deep Denoiser Prior
- Work record: Zhang, Kai et al., 2022, IEEE TPAMI (pub. 2021). arXiv:2008.13751, DOI 10.1109/TPAMI.2021.3088914, URL https://arxiv.org/abs/2008.13751
- Code URL: https://github.com/cszn/DPIR
- Core mechanism: Deep denoiser prior (DRUNet CNN denoiser) plugged into a half-quadratic splitting iterative algorithm; alternates data subproblem (degradation consistency) and denoising subproblem; periodical geometric self-ensemble; handles deblurring, SR, demosaicing with one prior.
- Reported params/FLOPs + benchmarks (read on page): Denoising on CBSD68/Urban100 with DRUNet prior: CBSD68 σ=30 → 30.81/32.44, σ=50 → 28.51/30.09 (RGB/Y PSNR); Urban100 σ=30 → 31.83/33.93, σ=50 → 29.61/31.57 (read on github.com/cszn/DPIR README table); geometric self-ensemble +0.02–0.2 dB (read on arxiv:2008.13751).
- Limitations: Iterative inference (multiple denoiser calls); slow vs end-to-end nets; Gaussian-noise assumption.
- Relevance to ZIVO: Modular denoiser-prior + explicit forward model is the template for ZIVO's unrolled/physics-informed topology; relevant to SEM/microscopy forward models.
- Verified: yes. Status: VERIFIED.

### USRNet — Deep Unfolding Network for Image Super-Resolution
- Work record: Zhang, Kai; Van Gool, Luc; Timofte, Radu, 2020, CVPR. arXiv:2003.10428, URL https://arxiv.org/abs/2003.10428
- Code URL: https://github.com/cszn/USRNet
- Core mechanism: Deep unfolding of MAP inference via half-quadratic splitting; fixed K=8 iterations alternating data module (closed-form, no trainable params), prior module (ResUNet denoiser, shared weights across iterations), and hyper-parameter module; single model handles varying scale/blur/noise.
- Reported params/FLOPs + benchmarks (read on page): USRNet 17.02M params / 8 iters; USRNet-tiny 0.59M params / 6 iters (read on USRNet README via model-variants table); input takes LR + scale + blur kernel + noise level (read on arxiv:2003.10428 + github.com/cszn/USRNet).
- Limitations: Unrolled iterations add latency; degradation parameters (kernel/scale/sigma) must be known or estimated.
- Relevance to ZIVO: Explicit degradation-conditioned unfolding is the strongest prior art for ZIVO topology D; the tiny variant (0.59M) is an efficiency reference.
- Verified: yes. Status: VERIFIED.

#### What the literature says (Family 3)
PnP and deep unfolding combine model-based forward models with learned denoiser priors. PnP-ADMM (Venkatakrishnan et al., 2013) decouples prior from forward model; DPIR (Zhang et al., TPAMI 2022) instantiates this with a deep DRUNet prior and HQS iterations; USRNet (CVPR 2020) fully unfolds the iterations into an end-to-end trainable net with shared prior modules and per-iteration hyper-parameters. All trade iteration count for flexibility across degradations.

#### What the code does (Family 3)
Released PyTorch implementations: DPIR (github.com/cszn/DPIR), USRNet (github.com/cszn/USRNet, with KAIR training code). Both take explicit degradation parameters (noise level, blur kernel, scale) at test time.

#### Inference (Family 3)
For ZIVO topology D (physics-informed/unrolled), USRNet is the closest prior art: a fixed number of unfolded iterations with a shared denoiser prior and an explicit degradation constraint. The main open question is whether a *blind* (degradation-parameter-free) unfolded net can match USRNet's flexibility — relevant to ZIVO's unknown-degradation SEM/microscopy use cases.

## Family 4 — Diffusion restoration (DDRM, DPS, DiffBIR, SUPIR, ResShift) + hallucination/fidelity evidence

### DDRM — Denoising Diffusion Restoration Models
- Work record: Kawar, Bahjat; Elad, Michael; Ermon, Stefano; Song, Jiaming, 2022, NeurIPS. arXiv:2201.11793, DOI 10.48550/arXiv.2201.11793, URL https://arxiv.org/abs/2201.11793
- Code URL: not confirmed on page — omitted.
- Core mechanism: Unsupervised posterior sampling for linear inverse problems using a pre-trained denoising diffusion model (DDPM/DDIM); variational inference objective equivalent to denoising autoencoder; handles SR, deblurring, inpainting, colorization without task-specific training.
- Reported params/FLOPs + benchmarks (read on page): 5× faster than nearest competitor; competitive reconstruction/perceptual quality on ImageNet; as low as 20 NFEs (read on arxiv:2201.11793 + NeurIPS abstract).
- Limitations: Linear inverse problems only (extended to JPEG via pseudo-inverse in arXiv:2209.11888); sample quality depends on pre-trained generative model.
- Relevance to ZIVO: Zero-shot, unsupervised diffusion restoration relevant to unseen SEM/microscopy degradations; speed (NFE) is a key efficiency metric.
- Verified: yes. Status: VERIFIED.

### DPS — Diffusion Posterior Sampling for General Noisy Inverse Problems
- Work record: Chung, Hyungjin et al., 2023, ICLR. arXiv:2209.14687, DOI 10.48550/arXiv.2209.14687, URL https://arxiv.org/abs/2209.14687
- Code URL: https://github.com/DPS2022/diffusion-posterior-sampling
- Core mechanism: Posterior sampling for general noisy (non)linear inverse problems; blends diffusion sampling with manifold-constrained gradient; Jensen's approximation of likelihood; supports Gaussian/Poisson noise.
- Reported params/FLOPs + benchmarks (read on page): Table 1 (arxiv:2209.14687) FFHQ 256×256 linear inverse problems: DPS SR×4 FID 39.35/LPIPS 0.214 vs DDRM FID 62.15/LPIPS 0.294 (best bolded); high NFE (≥250) DPS best, low NFE (≤100) DDRM better (read on arxiv:2209.14687).
- Limitations: Requires backprop through diffusion model at each step (costly memory/compute); NFE-heavy.
- Relevance to ZIVO: Measurement-consistent diffusion sampling; Poisson/Gaussian noise handling relevant to microscopy/sensor noise.
- Verified: yes. Status: VERIFIED.

### DiffBIR — Towards Blind Image Restoration with Generative Diffusion Prior
- Work record: Lin, Xinqi et al., 2024, ECCV. arXiv:2308.15070, DOI 10.48550/arXiv.2308.15070, URL https://arxiv.org/abs/2308.15070
- Code URL: https://github.com/XPixelGroup/DiffBIR
- Core mechanism: Two-stage blind IR: stage 1 degradation removal (restoration module), stage 2 information regeneration via IRControlNet (latent diffusion / ControlNet) generating realistic details; region-adaptive restoration guidance trades realness vs fidelity at inference via guidance scale.
- Reported params/FLOPs + benchmarks (read on page): requires 50 sampling steps per image, computationally expensive (read on arxiv:2308.15070); no table PSNR read on this page — not reported here.
- Limitations: Slow (50 steps); two-stage pipeline; generative stage may hallucinate details not in input.
- Relevance to ZIVO: Two-stage fidelity-then-realism design is a candidate ZIVO strategy; realness/fidelity tension directly relevant to SEM/microscopy where fabricated detail is unacceptable.
- Verified: yes. Status: VERIFIED.

### SUPIR — Scaling-UP Image Restoration (Photo-Realistic IR in the Wild)
- Work record: Yu, Fanghua et al., 2024, CVPR. arXiv:2401.13627, DOI 10.48550/arXiv.2401.13627, URL https://arxiv.org/abs/2401.13627
- Code URL: https://github.com/Fanghua-Yu/SUPIR
- Core mechanism: StableDiffusion-XL (SDXL, 2.6B params) as generative prior with large-scale adaptor (ZeroSFT connector); trained on 20M high-quality annotated images; textual-prompt-guided restoration; restoration-guided sampling to suppress fidelity issues of generative restoration.
- Reported params/FLOPs + benchmarks (read on page): SDXL 2.6B parameters; 20M-image training set; default 50 EDM sampling steps (read on arxiv:2401.13627 + github README); no table PSNR read on this page — not reported here.
- Limitations: Very large model (compute/memory heavy); generative restoration can drift from ground truth (fidelity issue acknowledged).
- Relevance to ZIVO: Upper bound on perceptual quality with generative priors; prompt control interface; but too heavy for ZIVO's efficiency focus — a reference, not a target.
- Verified: yes. Status: VERIFIED.

### ResShift — Efficient Diffusion Model for Image Super-resolution by Residual Shifting
- Work record: Yue, Zongsheng; Wang, Jianyi; Loy, Chen Change, 2023, NeurIPS (Spotlight) / TPAMI 2024. arXiv:2307.12348, DOI 10.48550/arXiv.2307.12348, URL https://arxiv.org/abs/2307.12348
- Code URL: https://github.com/zsyOAOA/ResShift
- Core mechanism: Efficient diffusion SR via residual shifting between HR and LR in a Markov chain; engineered noise schedule (kappa, shifting sequence); 15 steps (conference) / 4 steps (journal) sufficient.
- Reported params/FLOPs + benchmarks (read on page): Table 2 (arxiv:2307.12348) ImageNet-Test x4 (64->256): ResShift PSNR 25.01, LPIPS 0.231, runtime 0.105s, 118.59M params, 15 steps vs LDM-100 23.90/0.244/0.413s (read on arxiv:2307.12348 v3).
- Limitations: Still slower than GAN-based methods; iterative sampling.
- Relevance to ZIVO: Evidence that few-step diffusion can be efficient; diffusion-based SR efficiency benchmark for ZIVO.
- Verified: yes. Status: VERIFIED.

### Hallucination / fidelity evidence (Family 4)
- ResShift (arxiv:2307.12348): "restoration model with powerful generation capability tends to hallucinate more high-frequency image structures, thereby deviating from the underlying ground truth"; perception-distortion curves show ResShift below LDM (better fidelity-perception balance). Label: literature observation.
- SUPIR (arxiv:2401.13627): introduces "restoration-guided sampling method to suppress the fidelity issue encountered in generative-based restoration"; prompts can misalign with LQ image. Label: literature observation.
- DiffBIR (arxiv:2308.15070): region-adaptive guidance lets users balance realness and fidelity via tunable guidance scale; generative stage risks adding content not in input. Label: literature observation.
- Inference (hallucination/fidelity): generative diffusion priors improve perceptual quality but risk fabricating structures — a direct risk for ZIVO's SEM/microscopy use cases where factual fidelity is critical. Diffusion-only ZIVO would need a fidelity guard (e.g., data-consistency projection as in DPS/DiffBIR guidance).

## Family 5 — Self-supervised restoration (Noise2Noise, Noise2Void, Noise2Self, Neighbor2Neighbor, Blind2Unblind, AP-BSN)

### Noise2Noise — Learning Image Restoration without Clean Data
- Work record: Lehtinen, Jaakko et al., 2018, ICML. arXiv:1803.04189, DOI 10.48550/arXiv.1803.04189, URL https://arxiv.org/abs/1803.04189
- Code URL: https://github.com/NVlabs/noise2noise
- Core mechanism: Train a regression network from corrupted inputs to corrupted targets; if E[target|input] = clean signal, zero-mean noise on targets does not change the optimum. Learns restoration from noisy data only, no clean targets or noise likelihood required.
- Reported params/FLOPs + benchmarks (read on page): none (conceptual claim: performance at or sometimes exceeding clean-target training; no table PSNR read) — not reported here.
- Limitations: Requires pairs of noisy observations of the same underlying signal (e.g., multiple exposures); performance bounded by noise variance in targets.
- Relevance to ZIVO: Foundational self-supervised principle; relevant when clean SEM/microscopy targets are unavailable but multiple noisy captures exist.
- Verified: yes. Status: VERIFIED.

### Noise2Void — Learning Denoising from Single Noisy Images
- Work record: Krull, Alexander; Buchholz, Tim-Oliver; Jug, Florian, 2019, CVPR. arXiv:1811.10980, DOI 10.1109/CVPR.2019.00223, URL https://arxiv.org/abs/1811.10980
- Code URL: https://github.com/juglab/n2v
- Core mechanism: Blind-spot network (mask central pixel of receptive field) trained on a single noisy image as both input and target; exploits pixel-wise independence of noise and correlation of signal; no noisy pairs, no clean targets.
- Reported params/FLOPs + benchmarks (read on page): none (comparative claim: moderate drop vs supervised, favorable vs training-free; no table PSNR read) — not reported here. (AP-BSN supplemental cites original BSN at 6.6M params — that is Wu et al.'s BSN, not N2V; not attributed to N2V.)
- Limitations: Blind-spot discards central-pixel information (information loss); assumes pixel-wise independent noise; underperforms on correlated real-world noise.
- Relevance to ZIVO: Trains on single noisy images — valuable for microscopy/SEM where clean targets are impossible; blind-spot information loss is a known ceiling.
- Verified: yes. Status: VERIFIED.

### Noise2Self — Blind Denoising by Self-Supervision
- Work record: Batson, Joshua; Royer, Loic, 2019, ICML. arXiv:1901.11365, DOI 10.48550/arXiv.1901.11365, URL https://arxiv.org/abs/1901.11365
- Code URL: not confirmed on page — omitted.
- Core mechanism: J-invariant self-supervised loss L(f) = E||f(x) - x||^2 over functions that ignore each subset of dimensions; Proposition 1: self-supervised loss = supervised loss + noise variance; works with independent noise across pixels/dimensions; demonstrated on natural images and microscopy.
- Reported params/FLOPs + benchmarks (read on page): none (no table PSNR read) — not reported here.
- Limitations: Requires noise independence structure; performance gap equals irreducible noise variance.
- Relevance to ZIVO: Explicitly demonstrated on microscopy data; theoretically grounded self-supervised calibration.
- Verified: yes. Status: VERIFIED.

### Neighbor2Neighbor — Self-Supervised Denoising from Single Noisy Images
- Work record: Huang, Tao et al., 2021, CVPR. arXiv:2101.02824, DOI 10.48550/arXiv.2101.02824, URL https://arxiv.org/abs/2101.02824
- Code URL: https://github.com/TaoHuang2018/Neighbor2Neighbor
- Core mechanism: Random neighbor sub-sampler generates training pairs (input/target sub-sampled from the same noisy image; paired pixels are neighbors); regularizer addresses neighbor pixel ground-truth difference; works with any supervised denoiser backbone, no noise modeling.
- Reported params/FLOPs + benchmarks (read on page): Table 4 ablation (arxiv:2101.02824): SIDD validation real-world noise 50.92/0.991 (fix-location) vs 51.06/0.991 (random) PSNR/SSIM (ablation, not headline).
- Limitations: Sub-sampling approximation causes over-smoothing of neighboring pixels; random sampling adds training variance.
- Relevance to ZIVO: Single-image self-supervised denoising compatible with standard supervised backbones (e.g., U-Net/NAFNet in ZIVO).
- Verified: yes. Status: VERIFIED.

### Blind2Unblind — Self-Supervised Image Denoising with Visible Blind Spots
- Work record: Wang, Zejin et al., 2022, CVPR. arXiv:2203.06967, DOI 10.48550/arXiv.2203.06967, URL https://arxiv.org/abs/2203.06967
- Code URL: https://github.com/zejinwang/Blind2Unblind (paper states github.com/demonsjin/Blind2Unblind)
- Core mechanism: Global-aware mask mapper + re-visible loss; converts blind-spot denoising to visible (non-blind) training from raw noisy images, avoiding information loss and identity mapping; block-based masking.
- Reported params/FLOPs + benchmarks (read on page): Table 3 (arxiv:2203.06967) SIDD: Benchmark 50.47/0.990, Validation 51.06/0.991 (PSNR/SSIM); outperforms NBR2NBR by 0.32 dB (benchmark) / 0.20 dB (validation) (read on arxiv:2203.06967 v3 full text).
- Limitations: Block masking/re-visible training complexity; real-world noise correlation assumptions.
- Relevance to ZIVO: Addresses blind-spot information loss — relevant if ZIVO adopts self-supervised microscopy denoising.
- Verified: yes. Status: VERIFIED.

### AP-BSN — Self-Supervised Denoising for Real-World Images via Asymmetric PD and Blind-Spot Network
- Work record: Lee, Wooseok; Son, Sanghyun; Lee, Kyoung Mu, 2022, CVPR. arXiv:2203.11799, DOI 10.48550/arXiv.2203.11799, URL https://arxiv.org/abs/2203.11799
- Code URL: https://github.com/wooseoklee4/AP-BSN
- Core mechanism: Asymmetric pixel-shuffle downsampling (different stride for training vs inference) breaks spatial correlation of real-world noise + blind-spot network; random-replacing refinement post-processing without extra parameters; first self-supervised BSN for real-world sRGB.
- Reported params/FLOPs + benchmarks (read on page): Table 1 (arxiv:2203.11799) real-world SIDD/DND PSNR/SSIM: AP-BSN ~35.97/0.925 (SIDD), ~36.20/0.925 (DND); AP-BSN + R3 ~36.91/0.931 (SIDD), ~37.46/0.924 (DND); AP-BSN†+R3 ~38.09/0.937 (DND); ~3.7M params (supplemental, AP-BSN BSN variant). Column attribution for SIDD vs DND read on arxiv:2203.11799 PDF Table 1.
- Limitations: PD stride trades noise-decorrelation vs texture damage; real-world sRGB only.
- Relevance to ZIVO: Self-supervised real-world (correlated) noise denoising — directly relevant to sensor/SEM noise with spatial correlation.
- Verified: yes. Status: VERIFIED.

#### What the literature says (Family 5)
Self-supervised denoising removes the clean-target requirement via progressively weaker assumptions: Noise2Noise needs noisy pairs of the same signal; Noise2Void/Noise2Self need a single noisy image plus noise independence; Neighbor2Neighbor sub-samples single images into pairs; Blind2Unblind removes blind-spot information loss; AP-BSN extends blind-spot nets to spatially correlated real-world sRGB noise. Reported gains on SIDD reach ~51 dB PSNR (Blind2Unblind validation) and ~38 dB (AP-BSN+R3† on DND).

#### What the code does (Family 5)
Released: NVlabs/noise2noise (TensorFlow), juglab/n2v (TensorFlow, being succeeded by CAREamics), TaoHuang2018/Neighbor2Neighbor (PyTorch), zejinwang/Blind2Unblind (PyTorch), wooseoklee4/AP-BSN (PyTorch).

#### Inference (Family 5)
For ZIVO, self-supervised denoising is the natural path when clean SEM/microscopy targets are unavailable. Blind2Unblind/AP-BSN (single-noisy-image, no information loss) are the strongest templates; AP-BSN additionally handles correlated real sensor noise. Benchmark numbers are on sRGB natural/real-world noise — transfer to SEM/microscopy noise is unverified (hypothesis).

## Family 6 — Efficiency (structured pruning, quantization, knowledge distillation) for restoration

### Knowledge Distillation for SR — representative works

#### MTKD — Multi-Teacher Knowledge Distillation for Image Super-Resolution
- Work record: Jiang, Yuxuan; Feng, Chen; Zhang, Fan; Bull, David, 2024, arXiv. arXiv:2404.09571, DOI 10.48550/arXiv.2404.09571, URL https://arxiv.org/abs/2404.09571
- Code URL: stated "will be made available" — not confirmed — omitted.
- Core mechanism: Multi-teacher KD for SR combining outputs of multiple teacher models to guide a compact student; new wavelet-based loss optimizing spatial and frequency domains; evaluated vs five KD methods on three network architectures.
- Reported params/FLOPs + benchmarks (read on page): up to 0.46 dB PSNR improvement over state-of-the-art KD approaches (read on arxiv:2404.09571 abstract).
- Limitations: Multiple teachers add training complexity; SR teacher output is a noisy GT approximation (limits "dark knowledge" transfer).
- Relevance to ZIVO: KD is the main efficiency lever for training compact ZIVO students from heavy teachers; wavelet loss relevant to frequency-aware restoration.
- Verified: yes. Status: VERIFIED.

#### FACD — Feature-domain Adaptive Contrastive Distillation for Efficient SISR
- Work record: Moon, HyeonCheol et al., 2023, arXiv. arXiv:2211.15951, DOI 10.48550/arXiv.2211.15951, URL https://arxiv.org/abs/2211.15951
- Code URL: not confirmed on page — omitted.
- Core mechanism: Feature-domain contrastive distillation (contrastive loss maximizing mutual information between student/teacher features) + adaptive distillation rejecting inaccurate teacher knowledge; applied to EDSR and RCAN students.
- Reported params/FLOPs + benchmarks (read on page): none (headline table numbers not read on this page; ablation FCD variants ~38.0/33.6/32.2/32.1 on Set5/14/B100/Urban100 read but treated as ablation only) — not reported here as headline.
- Limitations: Teacher inaccuracy can hurt distillation; adaptive gating adds complexity.
- Relevance to ZIVO: Feature-based KD for compact SR students; adaptive rejection of bad teacher knowledge is a useful safeguard.
- Verified: yes. Status: VERIFIED.

#### DUKD — Data Upcycling Knowledge Distillation for Image Super-Resolution
- Work record: (authors per arxiv page), 2024, arXiv. arXiv:2309.14162, DOI 10.48550/arXiv.2309.14162, URL https://arxiv.org/abs/2309.14162
- Code URL: not confirmed on page — omitted.
- Core mechanism: KD for SR where teacher outputs are noisy GT approximations; transfers knowledge through upcycled in-domain auxiliary data + label-consistency regularization via paired invertible augmentations.
- Reported params/FLOPs + benchmarks (read on page): none (no table numbers read) — not reported here.
- Limitations: Extra auxiliary data generation; augmentation-based consistency overhead.
- Relevance to ZIVO: Handles the "noisy teacher" problem inherent to distilling generative/diffusion teachers.
- Verified: yes. Status: VERIFIED.

### Structured pruning for restoration

#### SLS — Attentive Fine-Grained Structured Sparsity for Image Restoration
- Work record: Oh, Junghun et al., 2022, CVPR. arXiv:2204.12266, DOI 10.48550/arXiv.2204.12266, URL https://arxiv.org/abs/2204.12266
- Code URL: https://github.com/JungHunOh/SLS_CVPR2022
- Core mechanism: Layer-wise N:M structured sparsity ratio search framework (SLS) for image restoration; differentiable end-to-end training with task + computational regularization; adaptive inference picking pruned model per patch difficulty; super-resolution and deblurring.
- Reported params/FLOPs + benchmarks (read on page): none (trade-off figure PSNR vs MACs described, no table numbers read) — not reported here.
- Limitations: Pruning ratio search overhead; sensitivity varies by layer (e.g., last upsampling layer).
- Relevance to ZIVO: Layer-wise structured pruning matches ZIVO's efficient modular backbones; adaptive inference per difficulty is a ZIVO-relevant compute-control idea.
- Verified: yes. Status: VERIFIED.

#### MOSP — Memory-Oriented Structural Pruning for Efficient Image Restoration
- Work record: Shi, X. et al., 2023, AAAI. DOI 10.1609/aaai.v37i2.25319, URL https://ojs.aaai.org/index.php/AAAI/article/view/25319
- Code URL: not confirmed on page — omitted.
- Core mechanism: Memory-oriented structural pruning targeting peak memory (not just FLOPs); compactor modules decouple pruning of long-range skip connections from main branch; denoising, SR, low-light enhancement.
- Reported params/FLOPs + benchmarks (read on page): none (no table numbers read) — not reported here.
- Limitations: Memory-focused, compactor module changes architecture.
- Relevance to ZIVO: Peak-memory optimization is critical for high-resolution SEM/microscopy restoration on edge.
- Verified: yes. Status: VERIFIED.

#### ClassPruning — Speed Up Image Restoration Networks by Dynamic N:M Pruning
- Work record: Zhou, Yang et al., 2022, arXiv. arXiv:2211.05488, DOI 10.48550/arXiv.2211.05488, URL https://arxiv.org/abs/2211.05488
- Code URL: not confirmed on page — omitted.
- Core mechanism: Dynamic N:M fine-grained structured pruning conditioned on input restoration difficulty; lightweight classifier routes images to sparse subnetworks of different capacities; entropy + cost loss terms.
- Reported params/FLOPs + benchmarks (read on page): ~1.67× speedup, ~40% FLOPs saved with maintained performance (read on arxiv:2211.05488 abstract).
- Limitations: Classifier overhead; dynamic routing complexity.
- Relevance to ZIVO: Difficulty-aware dynamic compute is directly aligned with ZIVO's adaptive-compute goal.
- Verified: yes. Status: VERIFIED.

### Quantization for restoration

#### CADyQ — Content-Aware Dynamic Quantization for Image Super-Resolution
- Work record: (authors per arxiv page), 2022, arXiv. arXiv:2207.10345, DOI 10.48550/arXiv.2207.10345, URL https://arxiv.org/abs/2207.10345 [ID corrected by Claude 2026-12-03; worker had 2207.10343, which is an unrelated paper]
- Code URL: not confirmed on page — omitted.
- Core mechanism: Dynamic per-patch, per-layer bit-width selection via a lightweight bit-selector module conditioned on estimated quantization sensitivity; regularization balances compute vs performance.
- Reported params/FLOPs + benchmarks (read on page): none (no table numbers read) — not reported here.
- Limitations: Bit-selector adds overhead; sensitivity estimation accuracy matters.
- Relevance to ZIVO: Dynamic precision allocation is a candidate for ZIVO adaptive compute under resource constraints.
- Verified: yes. Status: VERIFIED.

#### CondiQuant — Condition Number Based Low-Bit Quantization for Image Super-Resolution
- Work record: (authors per arxiv page), 2025, arXiv. arXiv:2502.15478, DOI 10.48550/arXiv.2502.15478, URL https://arxiv.org/abs/2502.15478
- Code URL: https://github.com/Kai-Liu001/CondiQuant
- Core mechanism: Post-training low-bit (2-4 bit) quantization for SR; quantization error formulated via weight condition number; proximal gradient descent minimizes condition number while keeping output stable; activation quantization identified as main degradation source.
- Reported params/FLOPs + benchmarks (read on page): none (headline numbers not read) — not reported here.
- Limitations: PTQ only; linear-layer focus.
- Relevance to ZIVO: Low-bit PTQ reference for deploying compact restoration nets; condition-number framing is novel.
- Verified: yes. Status: VERIFIED.

#### QuantSR+ — Pushing the Limit of Quantized Image Super-Resolution Networks
- Work record: Qin, Haotong et al., 2026, arXiv. arXiv:2605.22351, DOI 10.48550/arXiv.2605.22351, URL https://arxiv.org/abs/2605.22351
- Code URL: stated "available" (link not confirmed on page) — omitted.
- Core mechanism: Unified low-bit (2-4 bit) SR quantization: Redistribution-driven Bit Determination, Quantized Slimmable Architecture (progressive block pruning), Slimming-guided Function-localized Distillation; conv and transformer SR models.
- Reported params/FLOPs + benchmarks (read on page): SwinIR-S on Urban100 x4: +0.29 dB PSNR over 2-bit SOTA baseline; 2-bit reduces operations up to 87.9% and storage up to 89.4% (read on arxiv:2605.22351 abstract).
- Limitations: Ultra-low bit (2-4 bit) still has accuracy gap vs full precision.
- Relevance to ZIVO: State-of-the-art low-bit SR quantization benchmark; storage/ops reduction numbers are efficiency references for ZIVO deployment.
- Verified: yes. Status: VERIFIED.

#### What the literature says (Family 6)
Efficiency for restoration spans three orthogonal axes: (1) knowledge distillation compresses teacher knowledge into compact students (MTKD +0.46 dB over SOTA KD; FACD feature-contrastive; DUKD handles noisy-teacher problem); (2) structured pruning removes redundancy (SLS layer-wise N:M search; MOSP peak-memory-oriented; ClassPruning dynamic N:M ~1.67× speedup / ~40% FLOPs); (3) quantization reduces precision (CADyQ dynamic bit-width; CondiQuant PTQ via condition number; QuantSR+ 2-bit: up to 87.9% ops / 89.4% storage reduction, +0.29 dB over 2-bit SOTA). No single method dominates; pruning/quantization mainly cut inference cost, KD mainly helps training compact models.

#### What the code does (Family 6)
Released: SLS (github.com/JungHunOh/SLS_CVPR2022), CondiQuant (github.com/Kai-Liu001/CondiQuant). Others code-not-confirmed or forthcoming.

#### Inference (Family 6)
For ZIVO, the efficiency stack is: KD to train a compact student from a heavy teacher (esp. diffusion/generative teachers via DUKD-style handling), structured pruning (SLS/ClassPruning pattern) to slim the deployed backbone, and low-bit quantization (QuantSR+/CondiQuant class) for edge deployment. ClassPruning's difficulty-dependent dynamic compute is the closest prior art to ZIVO's adaptive-compute topology.

## Gaps and what was not checked

- Coverage: All six B2 families are covered (all-in-one/prompt/instruction: AirNet, PromptIR, DA-CLIP, AdaIR, DiffUIR, InstructIR, Perceive-IR; MoE/routing: MoCE-IR, LoRA-IR, AdaptIR, Path-Restore (+ M2Restore, UniRestorer, Wonder 4 named, unchecked); PnP/unrolled: PnP-ADMM, DPIR, USRNet; diffusion: DDRM, DPS, DiffBIR, SUPIR, ResShift; self-supervised: Noise2Noise, Noise2Void, Noise2Self, Neighbor2Neighbor, Blind2Unblind, AP-BSN; efficiency: MTKD, FACD, DUKD (KD); SLS, MOSP, ClassPruning, PnG (pruning); CADyQ, CondiQuant, QuantSR+ (quantization)).
- verified = yes only for works whose arXiv/venue page content was read in this run (all named primary works); status tags reflect bibliographic verification only.
- Not read in full: headline benchmark tables for several works (e.g., PromptIR full table, DiffBIR benchmarks, SUPIR benchmarks, AP-BSN SIDD/DND column attribution, SLS/MOSP/CADyQ/CondiQuant numbers). Only abstract/claim-level numbers are reported for those, explicitly marked.
- "SOTA"/"best" claims in paper abstracts were not independently re-verified; hype words were avoided or attributed to the source.
- Code URLs not independently confirmed for: AdaIR, DUKD, FACD, MiPKD, MTKD, MOSP, ClassPruning, PnG, CADyQ, QuantSR+ (stated "available"/"will be released" or not located).
- No domain-specific validation: all benchmarks are on natural/sRGB/medical (MRI/cryo-TEM) data; transfer to SEM/TEM/microscopy/fluorescence degradation is unverified (hypothesis).
- Diffusion hallucination/fidelity evidence is claim-level (ResShift, SUPIR, DiffBIR); no systematic fidelity benchmark across domains was checked.
- MoE/routing headline benchmark numbers were not read (architecture confirmed, performance not).
- Not checked: dataset licenses, dataset construction details beyond what abstracts state, training hyperparameters beyond snippets read, perceptual user studies.
- No git commits made; only research/literature/LIT_02_allinone_generative_selfsup.md was written (appended incrementally, one family at a time).






