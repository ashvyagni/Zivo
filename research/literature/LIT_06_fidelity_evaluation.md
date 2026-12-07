# LIT_06 — Fidelity and Hallucination Evaluation of Learned Image Restoration

Brief L2: literature review on fidelity/hallucination evaluation of learned image restoration.
Scope: published work 2016–2026, five topic groups.
Rule: verified = yes only if page fetched this run. No invented papers/authors/venues/IDs.

Known (do not re-list unless adding facts): arXiv 2012.00646 (Bhadra), 2104.14037 (Li), 2402.10010, 2512.03345 (HalluGen), 2512.09806 (CHEM), 2202.05265 (Angelopoulos).

## Topic 1: Task-based image quality / model-observer evaluation (CT, MRI, PET, microscopy)

### 2012.00646 — Bhadra et al., "On hallucinations in tomographic image reconstruction"
- **Year:** 2020 | **Venue:** arXiv (eess.IV) | **arXiv:** 2012.00646 | **DOI:** 10.48550/arXiv.2012.00646
- **verified:** yes
- **Method:** decomposes image estimates into generalized measurement and null components; introduces a "hallucination map" to characterize false structures from learned priors in tomographic reconstruction; numerical study on a stylized tomographic modality.
- **What it measures:** per-image hallucination/false-structure localization; needs ground truth for null-component comparison; offline (post-reconstruction analysis).

### 2104.14037 — Li et al., "Assessing the Impact of Deep Neural Network-based Image Denoising on Binary Signal Detection Tasks"
- **Year:** 2021 | **Venue:** arXiv (eess.IV) | **arXiv:** 2104.14037 | **DOI:** 10.48550/arXiv.2104.14037
- **verified:** yes
- **Method:** task-based image quality of DNN denoising using ideal observer (IO) and linear numerical observers; binary signal detection under signal-known-exactly (SKE)/background-known-statistically (BKS); detection efficiencies computed.
- **What it measures:** per-image detection AUC/task performance; needs ground-truth signal/lesion; offline (post-denoising evaluation). Shows denoising can lose task-relevant information despite higher PSNR/SSIM.

### 2402.10010 — Lantz et al., "Enhancing signal detectability in learning-based CT reconstruction with a model observer inspired loss function"
- **Year:** 2024 | **Venue:** arXiv (physics.med-ph) | **arXiv:** 2402.10010 | **DOI:** 10.48550/arXiv.2402.10010
- **verified:** yes
- **Method:** training loss inspired by the model observer framework to enhance weak-signal detectability in learning-based sparse-view CT reconstruction; evaluated on synthetic sparse-view breast CT.
- **What it measures:** per-image signal detectability; needs ground-truth signal; offline (training-time loss + post-reconstruction evaluation).

### 2212.12838 — Shi et al., "Task-based Assessment of Deep Networks for Sinogram Denoising with A Transformer-based Observer"
- **Year:** 2022 | **Venue:** arXiv (physics.med-ph) | **arXiv:** 2212.12838 | **DOI:** 10.48550/arXiv.2212.12838
- **verified:** yes
- **Method:** transformer-based model observer approximating the Laguerre-Gauss channelized Hotelling observer (LG-CHO) for SKE/BKS lesion detection; evaluates sinogram-domain CNN denoisers (RED-CNN, DnCNN) without reconstruction.
- **What it measures:** per-image signal detectability in sinogram domain; needs reference/ground-truth background; offline. Shows denoising can reduce lesion detectability despite higher PSNR/SSIM.

### 2501.09224 — Li et al., "Estimating Task-based Performance Bounds for Accelerated MRI Image Reconstruction Methods by Use of Learned-Ideal Observers"
- **Year:** 2025 | **Venue:** arXiv (physics.med-ph) | **arXiv:** 2501.09224 | **DOI:** 10.48550/arXiv.2501.09224
- **verified:** yes
- **Method:** CNN-approximated ideal observers (CNN-IOs) in raw measurement space to estimate task-based performance bounds for multi-coil SENSE MRI reconstruction; SKS/BKS binary detection; deep-generated stochastic brain models.
- **What it measures:** per-image task-performance upper bound; needs ground-truth object ensemble; offline. Shows U-Net improves RMSE/SSIM but loses small lesions at >=4x acceleration.

### 2211.13303 — Li et al., "On the impact of incorporating task-information in learning-based image denoising"
- **Year:** 2022 | **Venue:** arXiv (eess.IV) | **arXiv:** 2211.13303 | **DOI:** 10.48550/arXiv.2211.13303
- **verified:** yes
- **Method:** task-informed DNN denoising via transfer learning; hybrid loss with a numerical-observer (SLNN-NO) task component; investigates task-shift at inference; low-dose CT denoising.
- **What it measures:** per-image observer (SLNN-NO) AUC plus RMSE/SSIM trade-off; needs ground-truth signal; offline (training + post-denoising evaluation).

### 2210.12161 — Herman et al., "Task-Based Assessment for Neural Networks: Evaluating Undersampled MRI Reconstructions based on Human Observer Signal Detection"
- **Year:** 2022 | **Venue:** arXiv (eess.IV) | **arXiv:** 2210.12161 | **DOI:** 10.48550/arXiv.2210.12161
- **verified:** yes
- **Method:** U-Net reconstruction of 1-D undersampled MRI (2x–5x); human observer 2-AFC study for detecting a subtle blurred disk; compared against SSIM/NRMSE.
- **What it measures:** per-image human detection performance (2-AFC); needs human observers + ground-truth signal; offline. SSIM/NRMSE overestimate achievable undersampling vs human observers.

### 2510.00298 — Lu et al., "Observer-Usable Information as a Task-specific Image Quality Metric"
- **Year:** 2025 | **Venue:** arXiv (eess.IV), accepted IEEE TMI | **arXiv:** 2510.00298 | **DOI:** 10.48550/arXiv.2510.00298
- **verified:** yes
- **Method:** predictive V-information (V-info) as a task-specific IQ metric quantifying usable information for a family of sub-ideal observers; evaluated on stylized MRI restoration signal detection/discrimination.
- **What it measures:** per-image task-relevant information; correlates with ROC AUC; needs ground-truth/task variable; offline. More sensitive where conventional metrics saturate.

### 2203.07809 — Kastryulin et al., "Image Quality Assessment for Magnetic Resonance Imaging"
- **Year:** 2022 | **Venue:** arXiv (eess.IV), IEEE Access 2023 | **arXiv:** 2203.07809 | **DOI:** 10.48550/arXiv.2203.07809
- **verified:** yes
- **Method:** large MRI IQA study (14,700 subjective scores, 7 radiologists) on NN outputs for scan acceleration, motion correction, denoising; correlates with 35 FR/NR/distribution-based metrics.
- **What it measures:** population-level radiologist perception (SNR, CNR, artifacts); needs ground-truth/distortions; offline (human study). Top metrics: DISTS, HaarPSI, VSI, FID-VGG16.

## Topic 2: Hallucination / false-structure metrics for SR and restoration

### 2512.03345 — Kim et al., "HalluGen: Synthesizing Realistic and Controllable Hallucinations for Evaluating Image Restoration"
- **Year:** 2025 | **Venue:** arXiv (cs.CV) | **arXiv:** 2512.03345 | **DOI:** 10.48550/arXiv.2512.03345
- **verified:** yes
- **Method:** diffusion-based framework synthesizing controllable hallucinations (type, location, severity); 4,350 annotated images from 1,450 brain MRs; introduces SHAFE (Semantic Hallucination Assessment via Feature Evaluation) metric and reference-free detectors.
- **What it measures:** per-image hallucination detection/sensitivity; FR via SHAFE + NR detectors; needs ground truth for SHAFE, NR detectors work at inference; offline dataset + online detectors.

### 2512.09806 — Li et al., "CHEM: Estimating and Understanding Hallucinations in Deep Learning for Image Processing"
- **Year:** 2025 | **Venue:** arXiv (cs.CV) | **arXiv:** 2512.09806 | **DOI:** 10.48550/arXiv.2512.09806
- **verified:** yes
- **Method:** Conformal Hallucination Estimation Metric (CHEM) using wavelet/shearlet feature localization + conformalized quantile regression; distribution-free hallucination level assessment; evaluated on astronomical deconvolution (CANDELS) and natural SR (DIV2K).
- **What it measures:** per-image/pixel hallucination-prone regions; needs ground truth for calibration/evaluation; offline conformal calibration, online inference. Links U-Net architecture to hallucination propensity.

### 2507.14367 — Ren et al., "Hallucination Score: Towards Mitigating Hallucinations in Generative Image Super-Resolution"
- **Year:** 2025 | **Venue:** arXiv (cs.CV) | **arXiv:** 2507.14367 | **DOI:** 10.48550/arXiv.2507.14367
- **verified:** yes
- **Method:** MLLM-based Hallucination Score (HS, 1–5) assessing generated content against LRI and GTI; FR and NR (GPT-NR) variants; HS proxies as differentiable rewards for fine-tuning diffusion GSR.
- **What it measures:** per-image hallucination level; FR (with GTI) and NR variants; needs GT for FR; offline (scoring), online (NR inference). HS orthogonal to fidelity and NR quality.

### 2610.25770 — Ryou et al., "VHA: VQA-based Hallucination Assessment for Generative Image Super-Resolution"
- **Year:** 2026 | **Venue:** arXiv (cs.CV) | **arXiv:** 2610.25770 | **DOI:** 10.48550/arXiv.2610.25770
- **verified:** yes
- **Method:** bidirectional VQA-based hallucination assessment (VHA) using VLM Q/A pairs scored under GT and SR; forward (content preservation) + reverse (unsupported addition) scores; lightweight VHA+ predictor; VHA-bench human study.
- **What it measures:** per-image hallucination; FR (needs GT + SR); offline benchmark + online VHA+ inference.

### 2603.04673 — Kc et al., "sFRC for assessing hallucinations in medical image restoration"
- **Year:** 2026 | **Venue:** arXiv (cs.CV), TechRxiv 2025 | **arXiv:** 2603.04673 | **DOI:** 10.48550/arXiv.2603.04673
- **verified:** yes
- **Method:** scanning Fourier Ring Correlation (sFRC) over small patches comparing DL outputs to references; parameters from expert annotations or theory-based hallucination maps; CT SR, CT sparse-view, MRI subsampled restoration.
- **What it measures:** per-image/patch hallucinated features; needs reference counterpart; offline (patch-wise FRC analysis). Quantifies hallucination rates in-distribution vs OOD and vs subsampling rate.

### 2405.16475 — Cohen et al., "Looks Too Good To Be True: An Information-Theoretic Analysis of Hallucinations in Generative Restoration Models"
- **Year:** 2024 | **Venue:** arXiv (cs.LG) | **arXiv:** 2405.16475 | **DOI:** 10.48550/arXiv.2405.16475
- **verified:** yes
- **Method:** information-theoretic analysis linking uncertainty and perception in generative restoration; proves minimal uncertainty grows with perception; experiments on super-resolution and inpainting.
- **What it measures:** population-level uncertainty-perception trade-off; theoretical (offline analysis); relates distortion, uncertainty, perception.

## Topic 3: Perception–distortion trade-off and matched-distortion evaluation

### 1711.06077 — Blau & Michaeli, "The Perception-Distortion Tradeoff"
- **Year:** 2018 | **Venue:** CVPR 2018 (long oral), arXiv (cs.CV) | **arXiv:** 1711.06077 | **DOI:** 10.1109/CVPR.2018.00652
- **verified:** yes
- **Method:** mathematical proof that distortion and perceptual quality are opposed; defines perception-distortion function P(D); shows GANs approach the bound; extensive SR algorithm comparison.
- **What it measures:** population-level distortion vs perceptual quality (real-vs-fake discrimination); needs ground truth + natural image distribution; offline theoretical framework.

### 2107.02555 — Freirich, Michaeli, Meir, "A Theory of the Distortion-Perception Tradeoff in Wasserstein Space"
- **Year:** 2021 | **Venue:** arXiv (cs.CV/eess.IV) | **arXiv:** 2107.02555 | **DOI:** 10.48550/arXiv.2107.02555
- **verified:** yes
- **Method:** extends perception-distortion tradeoff to Wasserstein space; characterizes optimal estimators under Wasserstein distortion-perception constraints.
- **What it measures:** population-level distortion-perception frontier; offline theory; generalization of Blau & Michaeli to Wasserstein geometry.

### 2205.03584 — Zhang et al., "SPQE: Structure-and-Perception-Based Quality Evaluation for Image Super-Resolution"
- **Year:** 2022 | **Venue:** arXiv (eess.IV) | **arXiv:** 2205.03584 | **DOI:** 10.48550/arXiv.2205.03584
- **verified:** yes
- **Method:** unified SR-IQA metric balancing no-reference perceptual quality and referenced structural similarity with adaptive weights; two deep regressors for NR and referenced scores.
- **What it measures:** per-image SR quality; FR + NR hybrid; needs GT for referenced part; offline metric computation.

### 1612.05890 — Ma et al., "Learning a No-Reference Quality Metric for Single-Image Super-Resolution"
- **Year:** 2016 | **Venue:** arXiv (cs.CV), CVIU | **arXiv:** 1612.05890 | **DOI:** 10.48550/arXiv.1612.05890
- **verified:** yes
- **Method:** no-reference metric learned from human perceptual scores; low-level statistical features in spatial/frequency domains; two-stage regression to predict SR quality without GT.
- **What it measures:** per-image perceptual quality; NR (no GT needed); offline training + online inference. Human-subject study based.

## Topic 4: Uncertainty / reliability estimates for restored images

### 2202.05265 — Angelopoulos et al., "Image-to-Image Regression with Distribution-Free Uncertainty Quantification and Applications in Imaging"
- **Year:** 2022 | **Venue:** arXiv (cs.LG) | **arXiv:** 2202.05265 | **DOI:** 10.48550/arXiv.2202.05265
- **verified:** yes
- **Method:** conformal prediction for image-to-image regression; per-pixel uncertainty intervals with user-specified coverage; distribution-free guarantees; evaluated on quantitative phase microscopy, accelerated MRI, super-resolution TEM of Drosophila brain.
- **What it measures:** per-pixel/per-image uncertainty intervals; needs calibration ground truth; offline calibration + online inference. Flags unreliable outputs via interval width.

### 1906.05478 — Mohan et al., "Robust and interpretable blind image denoising via bias-free convolutional neural networks"
- **Year:** 2019 | **Venue:** arXiv (eess.IV) | **arXiv:** 1906.05478 | **DOI:** 10.48550/arXiv.1906.05478
- **verified:** yes
- **Method:** bias-free CNNs (BF-CNNs) for denoising; locally linear/homogeneous maps enabling Jacobian/sensitivity analysis with linear-algebraic tools; projects onto adaptively-selected low-dimensional subspace.
- **What it measures:** per-image denoising sensitivity via Jacobian; no GT needed for locality analysis; offline (post-training analysis). Bias-free improves cross-noise-level generalization.

### 2502.05127 — Everink et al., "Self-supervised Conformal Prediction for Uncertainty Quantification in Imaging Problems"
- **Year:** 2025 | **Venue:** arXiv | **arXiv:** 2502.05127 | **DOI:** 10.48550/arXiv.2502.05127
- **verified:** yes
- **Method:** self-supervised conformal prediction using Stein's Unbiased Risk Estimator (SURE) to self-calibrate from noisy measurements without ground truth; denoising and deblurring demos.
- **What it measures:** per-pixel/per-image uncertainty intervals with marginal coverage; no GT calibration needed; offline calibration + online inference.

### 2507.14760 — Barbastathis et al., "QUTCC: Quantile Uncertainty Training and Conformal Calibration for Imaging Inverse Problems"
- **Year:** 2026 | **Venue:** arXiv | **arXiv:** 2507.14760 | **DOI:** 10.48550/arXiv.2507.14760
- **verified:** yes
- **Method:** simultaneous quantile regression U-Net with quantile embedding + spatially-adaptive conformal calibration; pixel-marginal coverage guarantees; evaluated on denoising, accelerated MRI, quantitative phase microscopy; high-uncertainty regions locate hallucinations.
- **What it measures:** per-pixel uncertainty intervals + conditional PDFs; needs calibration data; offline calibration + online inference.

### 2008.08837 — Laves et al., "Uncertainty Estimation in Medical Image Denoising with Bayesian Deep Image Prior"
- **Year:** 2020 | **Venue:** arXiv | **arXiv:** 2008.08837 | **DOI:** 10.48550/arXiv.2008.08837
- **verified:** yes
- **Method:** Bayesian deep image prior with Monte Carlo dropout for aleatoric + epistemic uncertainty in medical denoising; uncertainty correlates with predictive error (well-calibrated).
- **What it measures:** per-pixel uncertainty maps; no training data needed (deep image prior); offline (optimization per image) + online MC dropout inference. Tackles hallucinations/artifacts.

### 2309.13598 — Manor & Michaeli, "On the Posterior Distribution in Denoising: Application to Uncertainty Quantification"
- **Year:** 2024 | **Venue:** arXiv | **arXiv:** 2309.13598 | **DOI:** 10.48550/arXiv.2309.13598
- **verified:** yes
- **Method:** relates posterior covariance to denoiser Jacobian (Theorem 2: μ₂(y) = σ² ∂μ₁/∂y); computes posterior principal components via Jacobian-vector products; fast, memory-efficient UQ for pre-trained denoisers.
- **What it measures:** per-region/per-image posterior uncertainty; no GT needed; offline (forward passes only). Tested on DDPM, SwinIR, CNNs, Noise2Void (microscopy).

## Topic 5: AI image enhancement in semiconductor metrology/inspection (CD-SEM, defect review)

### 2310.14815 — Sacchi, "Deep learning denoiser assisted roughness measurements extraction from thin resists with low SNR SEM images: analysis with SMILE"
- **Year:** 2023 | **Venue:** arXiv | **arXiv:** 2310.14815 | **DOI:** 10.48550/arXiv.2310.14815
- **verified:** yes
- **Method:** DL denoiser for High NA EUVL thin-resist SEM images; SMILE metrology software analyzes mean CD, SNR, uLER/uLWR PSD before/after denoising across resist thicknesses and integration frames.
- **What it measures:** per-image CD and roughness metrics; needs metrology software reference (no absolute GT CD); offline. Mean CD unchanged (<5%) after denoising; SNR up to +61%.

### 10.1117/12.2584803 — Dey et al., "SEM image denoising with unsupervised machine learning for better defect inspection and metrology"
- **Year:** 2021 | **Venue:** SPIE Metrology/Inspection/Process Control XXXV | **DOI:** 10.1117/12.2584803
- **verified:** yes
- **Method:** unsupervised U-Net denoising for CD-SEM without ground-truth/synthetic images; validated with MetroLER library; PSD comparison of noisy vs denoised.
- **What it measures:** per-image CD-SEM morphology preservation; needs metrology reference; offline. High-frequency noise reduced, low-frequency feature morphology unaltered.

### 2206.13505 — Dey et al., "Deep Learning-Based Defect Classification and Detection in SEM Images"
- **Year:** 2022 | **Venue:** arXiv | **arXiv:** 2206.13505 | **DOI:** 10.48550/arXiv.2206.13505
- **verified:** yes
- **Method:** ensemble deep learning (RetinaNet/ResNet/VGG) for defect classification on SEM images with unsupervised denoising pre-processing; comparative analysis noisy vs denoised for microbridge detection.
- **What it measures:** per-image defect detection mAP; needs labeled defect GT; offline. Denoising removes false-positive defects and improves defect inspection accuracy.

### 10.1117/12.3006709 — Okuda et al., "High throughput CD-SEM metrology using image denoising based on deep learning"
- **Year:** 2024 | **Venue:** SPIE Metrology, Inspection, and Process Control XXXVI | **DOI:** 10.1117/12.3006709
- **verified:** yes
- **Method:** supervised DL denoising for low-S/N CD-SEM with statistical monitoring module detecting deviations from training images; 100% deviated-image detection, 0% false detection.
- **What it measures:** per-image metrology success rate and precision; needs training-image reference distribution; offline training + online monitoring. Maintains measurement precision while improving throughput.

---

## Gaps and what was not checked

- PET and microscopy task-based evaluation (topic 1) beyond the MRI/CT papers listed; no dedicated PET model-observer denoising paper was fetched.
- Remote sensing and electron microscopy hallucination metrics (topic 2) beyond CHEM's astronomical deconvolution and TEM in Angelopoulos; no dedicated EM/remote-sensing hallucination metric paper fetched.
- Perception-distortion follow-ups on matched-distortion evaluation beyond Blau & Michaeli, Freirich et al., and SPQE; no dedicated "matched distortion" empirical study fetched.
- Jacobian/sensitivity analyses beyond Mohan et al. (bias-free CNNs) and Manor & Michaeli (posterior-Jacobian relation); no dedicated denoiser sensitivity benchmark fetched.
- Semiconductor papers beyond CD-SEM/defect inspection (Dey, Sacchi, Okuda); no dedicated EUVL or advanced-node review paper fetched beyond Sacchi; no patent or industry whitepaper reviewed.
- Verification relied on arXiv abstract pages only; full PDFs were not read, so method details are abstract-level only.
- Target 25–40 verified works: 29 verified, within range but toward the lower end.

## 5-line report

1. 29 works verified via arXiv/ publisher pages this run across the 5 brief topics (topic counts: T1=9, T2=6, T3=4, T4=6, T5=4).
2. All entries include title, first author, year, venue, arXiv ID/DOI/URL, verified=yes, 2-line method summary, and "what it measures" (population vs per-image; GT need; offline vs inference).
3. Task-based evaluation (T1) shows traditional metrics (PSNR/SSIM) can contradict lesion/signal detectability; model observers and human 2-AFC studies are the established alternative.
4. Hallucination metrics (T2) are a fast-growing 2024–2026 area (HalluGen, CHEM, Hallucination Score, VHA, sFRC) with both FR and NR approaches emerging for medical and generative restoration.
5. Uncertainty/reliability (T4) and semiconductor metrology (T5) remain under-covered relative to natural-image SR; conformal prediction and bias-free/Jacobian methods are the main UQ threads for restored images.
