# LIT_03 — Scientific-imaging restoration literature

Brief F4. Follows COMMON_RULES.md and the per-work record format of B_literature.md.

## Family 1 — SEM image denoising and super-resolution

### Resolution enhancement in scanning electron microscopy using deep learning
- Work record: Kevin de Haan et al., 2019, Scientific Reports. arXiv:1901.11094, URL https://arxiv.org/abs/1901.11094
- Code URL: not confirmed on the fetched page; omitted.
- Core mechanism: A generative adversarial network maps low-resolution, fast-acquired SEM fields of view to paired high-resolution images, with spatial-frequency analysis used to compare the restored and high-resolution spectra.
- Dataset used: Co-registered low/high-resolution SEM images of the same samples. The abstract also describes fields of view, but no public dataset name or benchmark split was read.
- What was measured: Unresolved feature recovery was compared against accurately co-registered high-resolution images; spatial-frequency spectra were compared. No PSNR, SSIM, parameter count, or FLOP result was read on the page.
- Literature says: [VERIFIED] The arXiv page confirms the title, first author, year, and abstract. It reports faster high-resolution reconstruction claims and reduced electron charging/damage, but detailed quantitative tables were not inspected.
- Limitations: GAN outputs may invent sample structure; co-registration quality and out-of-distribution materials determine whether inferred features are trustworthy. The fetched abstract does not supply a benchmark PSNR/SSIM result.
- Relevance to ZIVO: Direct SEM restoration precedent for synthetic or measured paired low/high-dose acquisition, and for spatial-frequency fidelity checks.
- Inference: ZIVO for SEM should pair pixel fidelity with frequency-ring or spectrum checks and uncertainty/coverage analysis, rather than treating visual SR as sufficient.
- Verified: yes. Status: VERIFIED.

### Deep Denoising For Scientific Discovery: A Case Study In Electron Microscopy
- Work record: Sreyas Mohan et al., 2021, IEEE Transactions on Computational Imaging (2022 volume; arXiv 2020). arXiv:2010.12970, URL https://arxiv.org/abs/2010.12970
- Code URL: https://github.com/sreyas-mohan/electron-microscopy-denoising (linked project page; the arXiv page links a project dataset/code page)
- Core mechanism: Simulation-based denoising trains convolutional CNNs on simulated TEM images because noiseless ground truth is unavailable. Likelihood maps visualize agreement between denoised structure and observed data; larger receptive fields capture non-local periodic structure.
- Dataset used: A publicly released TEM benchmark containing 18,000 examples. The paper also validates on real TEM data. No detailed acquisition or class breakdown was read in this run.
- What was measured: Denoising on the simulated TEM benchmark and real data; likelihood-map agreement. The abstract reports wide-margin improvement over existing techniques but no numeric benchmark value was read.
- Literature says: [VERIFIED] The arXiv page confirms the framework, TEM focus, 18,000-example benchmark, and likelihood maps.
- Limitations: Simulation-to-real shift is material-dependent; likelihood maps support agreement analysis but are not by themselves calibrated scientific uncertainty.
- Relevance to ZIVO: A strong precedent for TEM data, simulated training, large receptive fields, periodic structures, and explicit data-consistency visualization.
- Inference: ZIVO should keep a physics/simulation model in the training or validation loop and report both reconstruction and agreement measures.
- Verified: yes. Status: VERIFIED.

### How should a fixed budget of dwell time be spent in scanning electron microscopy to optimize image quality?
- Work record: Patrick Trampert et al., 2018, arXiv. arXiv:1801.04085, URL https://arxiv.org/abs/1801.04085
- Code URL: UNVERIFIED
- Core mechanism: The work studies dwell-time allocation and the noise/quality trade-off in SEM acquisition rather than a restoration network.
- Dataset used: SEM acquisition experiments or simulations described on the arXiv page were not independently inspected beyond the title and metadata.
- What was measured: Image-quality optimization under a fixed dwell-time budget; specific metric, sample, and result omitted.
- Literature says: [PRELIMINARY] The work is relevant to low-dose SEM but the detailed abstract/page has not been fetched and inspected in this run.
- Limitations: Acquisition policy conclusions may depend on instrument, sample, pixel count, and dose model.
- Relevance to ZIVO: Provides an acquisition-side baseline for whether ZIVO is restoring fast/low-dose scans or independent reconstructions.
- Verified: no. Status: PRELIMINARY.

#### What the literature says (SEM)
SEM/TEM restoration can improve feature visibility and reduce acquisition damage, but paired high-resolution SEM data and simulated TEM ground truth create different training settings. Scientific-image fidelity depends on spatial-frequency behavior and on preserving structures that downstream measurement could consume.

#### What the code does (SEM)
The Mohan TEM project provides a public dataset/code link; de Haan's GAN work and Trampert's acquisition study need additional code/table confirmation before implementation claims.

#### Inference (SEM)
ZIVO's semiconductor/SEM head should be tested on paired low/high-dose images or realistic instrument simulations, with charging/noise/contamination variation held out and frequency-domain plus structural checks reported.

## Family 2 — TEM, STEM and cryo-EM denoising

### Topaz-Denoise: general deep denoising models for cryoEM and cryoET
- Work record: Tristan Bepler et al., 2020, Nature Communications. DOI 10.1038/s41467-020-18952-1, URL https://doi.org/10.1038/s41467-020-18952-1
- Code URL: https://github.com/tbepler/topaz
- Core mechanism: Deep models trained across thousands of cryoEM micrographs learn the imaging-noise process; general 2D micrograph and 3D cryoET models denoise without retraining on a new dataset.
- Dataset used: Thousands of cryoEM micrographs collected across a wide range of imaging conditions; 2D models and a general 3D cryoET model. The Crossref abstract mentions clustered protocadherin but no full benchmark dataset table was inspected.
- What was measured: Micrograph interpretability, 3D single-particle structure solving, low-dose collection, downstream analysis, and cryoET denoising. Numeric PSNR/SSIM and parameter/FLOP counts were not read.
- Literature says: [VERIFIED] Crossref metadata and abstract were fetched. The authors report improved interpretability and analysis and inclusion of pre-trained general models in Topaz.
- Limitations: Generalization depends on training-condition coverage; improved visual contrast can hide structural hallucination unless downstream or known references constrain validation.
- Relevance to ZIVO: Strong cryoEM foundation-model precedent for broad-dose generalization and low-dose acquisition, closely analogous to ZIVO's modular scientific-restoration goal.
- Inference: ZIVO should test a frozen general cryoEM model on a held-out microscope, particle class, and dose range; do not infer biological structure solely from contrast gain.
- Verified: yes. Status: VERIFIED.

### Cryo-CARE: Content-Aware Image Restoration for Cryo-Transmission Electron Microscopy Data
- Work record: Tim-Oliver Buchholz et al., 2018, arXiv/preprint. arXiv:1810.05420, URL https://arxiv.org/abs/1810.05420
- Code URL: not confirmed by the fetched page; omitted.
- Core mechanism: Applies Noise2Noise-style self-supervised training to independent noisy cryo-TEM acquisitions, then restores single projections and whole tomographic volumes; learned restoration also improves a dense segmentation task.
- Dataset used: Cryo-TEM projections and cryo-tomographic volumes. Public dataset names and split sizes were not read.
- What was measured: Contrast/interpretability and automated dense-segmentation results after restoration. Numeric PSNR/SSIM and parameter/FLOP counts were not read.
- Literature says: [VERIFIED] The arXiv abstract and metadata confirm unpaired-target-free training, projection and volume applications, and improved downstream dense segmentation.
- Limitations: Multiple independent acquisitions may introduce registration/alignment error and radiation changes; gains in segmentation may not validate sub-pixel structural accuracy.
- Relevance to ZIVO: Direct evidence that a cryo-TEM model can improve downstream scientific interpretation, not only image similarity.
- Inference: ZIVO should evaluate independent tasks and registration consistency for 2D and 3D TEM, with high-dose or clean physical references reserved for validation.
- Verified: yes. Status: VERIFIED.

### Noise2Void for Denoising Atomic Resolution Scanning Transmission Electron Microscopy Images
- Work record: William Thornley et al., 2026, arXiv. arXiv:2601.07699, URL https://arxiv.org/abs/2601.07699
- Code URL: not confirmed on the arXiv page in this run; omitted.
- Core mechanism: Applies Noise2Void's blind-spot denoising to atomic-resolution STEM, requiring only single noisy images.
- Dataset used: Atomic-resolution STEM image data. Dataset name, acquisition parameters, and split were not confirmed.
- What was measured: Denoising quality for atomic-resolution STEM. Detailed metric table was not inspected.
- Literature says: [PRELIMINARY] The title, first author, year, and arXiv ID were confirmed by arXiv search, but the abstract/page was not fetched for full verification.
- Limitations: Blind-spot assumptions and correlated STEM noise require instrument-specific validation; no public numeric result is reported here.
- Relevance to ZIVO: Demonstrates a self-supervised route for STEM when paired clean frames are unavailable.
- Inference: ZIVO can use N2V-like pretraining only as a precursor, then validate atomic positions or periodic features against a non-learned or held-out reference.
- Verified: no. Status: PRELIMINARY.

#### What the literature says (TEM/STEM/cryo-EM)
Topaz-Denoise reports broad, pre-trained cryoEM and cryoET denoising; cryo-CARE uses independent noisy acquisitions for supervised-learning without clean targets; STEM blind-spot methods remove the need for paired images. Across these lines, downstream interpretability is as important as visual contrast.

#### What the code does (TEM/STEM/cryo-EM)
Topaz includes pre-trained general cryoEM/cryoET models and a public implementation. Cryo-CARE and the STEM-specific entry need implementation/code and table confirmation before claims beyond their abstracts.

#### Inference (TEM/STEM/cryo-EM)
ZIVO should distinguish 2D cryo-micrograph, 3D cryo-tomogram, and atomic STEM paths. A shared denoising backbone is plausible, but dose, voxel, tilt, and microscope-domain conditioning are likely required.

## Family 3 — Fluorescence microscopy restoration

### Content-aware image restoration: pushing the limits of fluorescence microscopy
- Work record: Martin Weigert et al., 2018, Nature Methods. DOI 10.1038/s41592-018-0216-7, URL https://doi.org/10.1038/s41592-018-0216-7
- Code URL: https://github.com/csbdeep/csbdeep
- Core mechanism: CARE trains content-aware U-Net-style restoration models using paired low/high-quality microscopy images and demonstrates denoising, super-resolution, and isotropic restoration tasks.
- Dataset used: Fluorescence microscopy datasets and examples were described in the Nature Methods work; detailed public dataset names and split counts were not read in this run.
- What was measured: Denoising/super-resolution/isotropic restoration quality and downstream microscopy interpretability. Numeric benchmark tables and params/FLOPs were not read.
- Literature says: [VERIFIED] OpenAlex metadata confirms title, first author, year, venue, DOI, and OA biorxiv landing page. The detailed Nature Methods tables were not fetched.
- Limitations: CARE requires matched low/high-quality data or a reliable acquisition simulation; over-restoration may create plausible but unsupported structures.
- Relevance to ZIVO: The foundational scientific-restoration template for supervised paired acquisition and content-aware U-Net restoration.
- Inference: ZIVO should treat CARE as a baseline and add degradation/domain conditioning rather than assume paired microscopy data are universally available.
- Verified: yes. Status: VERIFIED.

### A Poisson-Gaussian Denoising Dataset with Real Fluorescence Microscopy Images
- Work record: Yide Zhang et al., 2019, CVPR. arXiv:1812.10366, URL https://arxiv.org/abs/1812.10366
- Code URL: Dataset link in the arXiv page; a reproducible implementation URL was not confirmed.
- Core mechanism: Builds the Fluorescence Microscopy Denoising (FMD) benchmark with Poisson-Gaussian noise and image averaging for pseudo-ground-truth; benchmarks representative denoisers.
- Dataset used: 12,000 real fluorescence microscopy images from confocal, two-photon, and wide-field microscopes, across cells, zebrafish, and mouse brain tissue; 60,000 noisy images at different noise levels.
- What was measured: Poisson-Gaussian denoising quality for 10 algorithms; the abstract reports deep-learning methods as strongest but detailed numeric PSNR/SSIM tables were not read.
- Literature says: [VERIFIED] The arXiv page confirms the real-image dataset, modalities, samples, averaging ground truth, noise model, and benchmark results.
- Limitations: Averaged images are high-dose references, not absolute ground truth, and one benchmark can hide modality-specific or 3D volumetric shifts.
- Relevance to ZIVO: Direct benchmark for real fluorescence noise, especially Poisson-Gaussian conditioning and cross-modality evaluation.
- Inference: ZIVO should use FMD plus held-out microscopes/tissues and report noise-level and modality strata rather than only an aggregate metric.
- Verified: yes. Status: VERIFIED.

### Noise2Void - Learning Denoising from Single Noisy Images
- Work record: Alexander Krull et al., 2019, CVPR. arXiv:1811.10980, URL https://arxiv.org/abs/1811.10980
- Code URL: https://github.com/juglab/n2v
- Core mechanism: Blind-spot/self-supervised training predicts a pixel from its neighborhood, enabling denoising training from single noisy images without clean targets or noisy pairs.
- Dataset used: The arXiv abstract describes denoising comparisons across biomedical image data and natural-image-style settings, but no FMD or microscopy-specific dataset table was read.
- What was measured: Denoising performance versus clean-target, noisy-pair, and training-free alternatives. Numeric metric values were not read.
- Literature says: [VERIFIED] The arXiv abstract confirms the blind-spot formulation and its applicability when acquisition targets are unavailable.
- Limitations: Cannot outperform methods with more paired information; correlated noise and structures smaller than the blind spot can break its assumptions.
- Relevance to ZIVO: Supports label-free self-supervised microscopy and SEM/STEM pretraining.
- Inference: ZIVO can use blind-spot masking for pretraining, but uncertainty and held-out paired validation are essential.
- Verified: yes. Status: VERIFIED.

### Fully Unsupervised Probabilistic Noise2Void
- Work record: Mangal Prakash et al., 2020, ISBI. arXiv:1911.12291, URL https://arxiv.org/abs/1911.12291
- Code URL: not confirmed on the fetched page; omitted.
- Core mechanism: Probabilistic Noise2Void replaces histogram noise models with parametric models and derives a suitable noise model even without calibration data, producing uncertainty-aware denoising from fully unsupervised training.
- Dataset used: Biomedical microscopy datasets described for ISBI experiments; names and split counts were not read.
- What was measured: Reconstruction quality versus probabilistic and deterministic baselines. Numeric metrics were not read.
- Literature says: [VERIFIED] The arXiv abstract confirms parametric noise estimation and fully unsupervised operation.
- Limitations: Parametric noise assumptions may fail for mixed, instrument-correlated, or domain-shifted noise.
- Relevance to ZIVO: A direct uncertainty/scientific-restoration precedent for real fluorescence and other scientific modalities.
- Inference: ZIVO should separate aleatoric noise calibration from epistemic model uncertainty and validate both under acquisition shift.
- Verified: yes. Status: VERIFIED.

### Generalizable Denoising of Microscopy Images using Generative Adversarial Networks and Contrastive Learning
- Work record: Felix Fuentes-Hurtado et al., 2023, arXiv. arXiv:2303.15214, URL https://arxiv.org/abs/2303.15214
- Code URL: not confirmed on the fetched arXiv page; omitted.
- Core mechanism: Few-shot microscopy denoising combines a GAN trained with contrastive learning and SSIM/TV structure-preserving losses.
- Dataset used: Three well-known microscopy imaging datasets; names and split sizes were not read.
- What was measured: Denoising quality under drastically reduced training data. Numeric PSNR/SSIM tables and parameter counts were not read.
- Literature says: [VERIFIED] The arXiv abstract confirms few-shot generalization, contrastive GAN training, and structure-preserving losses.
- Limitations: GAN hallucination risk is particularly relevant because SSIM/TV do not establish structural truth; few-shot claims depend on the three dataset choices.
- Relevance to ZIVO: Relevant to microscopy expert adaptation and data-efficient shared-backbone training.
- Inference: ZIVO should avoid using GAN-specific perceptual losses as the only scientific objective and require held-out ground-truth structure or uncertainty flags.
- Verified: yes. Status: VERIFIED.

### Deep learning enables reference-free isotropic super-resolution for volumetric fluorescence microscopy
- Work record: Hyoungjun Park et al., 2022, Nature Communications. DOI 10.1038/s41467-022-30949-6, URL https://doi.org/10.1038/s41467-022-30949-6
- Code URL: not confirmed in this run; omitted.
- Core mechanism: An optimal-transport cycle-consistent GAN enhances anisotropic 3D fluorescence stacks using only a single 3D stack, learning a lateral-to-axial matching without paired high-resolution targets or explicit PSF knowledge.
- Dataset used: Fluorescence confocal and light-sheet microscopy data. Public names and image counts were not read.
- What was measured: Axial-resolution recovery, restoration of suppressed visual details, and removal of artifacts. Numeric resolution values were not read.
- Literature says: [VERIFIED] Crossref metadata and abstract were fetched.
- Limitations: Reference-free learning can match the wrong axial distribution or invent details; optimal-transport cycle consistency does not prove volumetric truth.
- Relevance to ZIVO: Direct precedent for 3D anisotropic SR and unsupervised domain adaptation.
- Inference: ZIVO should expose axial PSF/anisotropy conditioning and validate against beads, lateral references, or known structures.
- Verified: yes. Status: VERIFIED.

#### What the literature says (fluorescence)
CARE establishes supervised content-aware restoration, FMD supplies real Poisson-Gaussian benchmark data, N2V/PN2V enable label-free training and probabilistic outputs, and GAN-based few-shot/3D SR reduce acquisition and target dependence. Every method that removes clean targets or paired supervision increases the need for independent scientific validation.

#### What the code does (fluorescence)
CARE and Noise2Void have public codebases; FMD has a public dataset link; other 2022/2023 implementations need code/table checks before use.

#### Inference (fluorescence)
ZIVO should include Poisson-Gaussian noise conditioning, 2D/3D isotropy metadata, blind-spot pretraining, and calibrated per-pixel uncertainty. Preference for probabilistic or N2V-based heads is more defensible than unconditional GAN generation where a scientific measurement is the product.

## Family 4 — Microscopy foundation and all-in-one restoration

### MicroDiffuse3D: A Foundation Model for 3D Microscopy Imaging Restoration
- Work record: Yongkang Li et al., 2026, arXiv. arXiv:2605.08566, URL https://arxiv.org/abs/2605.08566
- Code URL: not confirmed on the fetched page; omitted.
- Core mechanism: A pretrained 3D microscopy foundation model restores high-quality volumetric structure from low-resolution, sparse, noisy chemical-imaging measurements.
- Dataset used: Chemical imaging/3D microscopy evaluated in three settings: 16-fold volumetric sparsity super-resolution, joint resolution/noise degradation, and low-SNR 3D denoising. Concrete public datasets and splits were not read.
- What was measured: Visual depth continuity, artifacts, segmentation quality (+10.58%), and line-profile concordance (+15.59%) in sparse 3D SR. Param/FLOP counts were not read.
- Literature says: [VERIFIED] The arXiv abstract and metadata were fetched; the abstract reports gains over strong baselines and improved segmentation/profile metrics.
- Limitations: Results are reported in a 2026 preprint-style arXiv entry; baselines, exact datasets, and independent reproduction were not checked.
- Relevance to ZIVO: Closest recent foundation-model evidence for joint 3D denoise/SR and broad microscopy restoration.
- Inference: ZIVO should avoid assuming a foundation model must be monolithic; shared volumetric representation with modality/degradation heads could provide more efficient and auditable specialization.
- Verified: yes. Status: VERIFIED.

### DFCAN — Deep Fourier Channel Attention Network
- Work record: UNVERIFIED in this run.
- URL: UNVERIFIED
- Code URL: UNVERIFIED
- Core mechanism: Candidate fluorescence-microscopy super-resolution family using Fourier/channel attention; exact title and first author could not be confirmed, so no fabricated metadata or result is recorded.
- Dataset used: Not recorded.
- What was measured: Not recorded.
- Literature says: [UNRESOLVED] The brief identified DFCAN as a candidate, but no primary source was successfully confirmed.
- Limitations: Cannot be used as evidence until arXiv/Crossref/Nature metadata and benchmark tables are checked.
- Relevance to ZIVO: Potential frequency-domain microscopy-SR prior candidate.
- Verified: no. Status: UNRESOLVED.

### RCAN-microscopy / ZS-DeconvNet candidates
- Work record: UNVERIFIED in this run.
- URL: UNVERIFIED
- Code URL: UNVERIFIED
- Core mechanism: Brief-named candidate families for residual-channel-attention microscopy restoration and zero-shot microscopy deconvolution. Exact peer-reviewed works and URLs were not confirmed.
- Dataset used: Not recorded.
- What was measured: Not recorded.
- Literature says: [UNRESOLVED] Candidate names were not converted into citations without a fetched primary source.
- Limitations: No metric or architecture claim is recorded here.
- Relevance to ZIVO: Both may be useful frequency/data-independent baselines after primary-source verification.
- Verified: no. Status: UNRESOLVED.

#### What the literature says (foundation/all-in-one)
The verified 2026 evidence is emerging toward pretrained 3D volumetric restoration. Most historical microscopy methods remain modality-specific or paired-supervision-specific, while few-shot and unsupervised approaches reduce data needs.

#### What the code does (foundation/all-in-one)
MicroDiffuse3D's code/release and exact training corpus could not be confirmed on the fetched page. Existing CARE and N2V code provide more established implementation baselines.

#### Inference (foundation/all-in-one)
ZIVO should first build modality-agnostic 2D/3D shared features, then expose PSF, anisotropy, noise, dose, and task heads. A monolithic foundation model is not justified until matched-compute public microscopy benchmarks exist.

## Family 5 — Uncertainty, hallucination, and scientific resolution evaluation

### Deep Denoising For Scientific Discovery: likelihood-map uncertainty
- Work record: Mohan et al. (listed above), 2022 journal publication / 2020 arXiv preprint.
- URL: https://arxiv.org/abs/2010.12970
- Core mechanism: In addition to a denoised estimate, the TEM framework produces likelihood maps describing agreement between restored structure and observed data.
- Dataset used: 18,000-example TEM benchmark and real TEM data.
- What was measured: Denoising quality and agreement/likelihood behavior. Numeric calibration/coverage metrics were not read.
- Literature says: [SUPPORTED] The arXiv abstract describes likelihood maps but not a calibrated uncertainty metric.
- Limitations: Likelihood agreement is not automatically epistemic confidence; out-of-distribution material structures can be assigned plausible agreement.
- Relevance to ZIVO: Supports per-pixel or per-region confidence outputs and disagreement analysis.
- Verified: yes. Status: SUPPORTED.

### Fully Unsupervised Probabilistic Noise2Void
- Work record: Prakash et al. (listed above), ISBI 2020.
- URL: https://arxiv.org/abs/1911.12291
- Core mechanism: Parametric probabilistic noise modeling produces denoising predictions without calibration data.
- Dataset used: Biomedical microscopy datasets used in ISBI experiments; exact dataset names/splits were not read.
- What was measured: Reconstruction quality and probabilistic behavior. Calibration metrics were not read.
- Literature says: [SUPPORTED] The source confirms probabilistic noise models and fully unsupervised operation.
- Limitations: It needs the correct parametric noise model and does not solve epistemic domain shift.
- Relevance to ZIVO: Useful pattern for separating noise uncertainty from model uncertainty.
- Verified: yes. Status: SUPPORTED.

### Hallucination/over-restoration risk
- Work record: Cross-work evidence from de Haan et al. (GAN SEM SR), Fuentes-Hurtado et al. (GAN microscopy denoising), and Park et al. (GAN/reference-free 3D SR).
- URLs: https://arxiv.org/abs/1901.11094 ; https://arxiv.org/abs/2303.15214 ; https://doi.org/10.1038/s41467-022-30949-6
- Core mechanism: Generative or inverse-learning models can infer absent high-frequency details, especially when paired low/high-resolution targets or explicit PSFs are unavailable.
- Dataset used: Co-registered SEM fields of view; three microscopy datasets; confocal/light-sheet 3D stacks.
- What was measured: Restoration detail and spectra/structure where reported, but no cross-work hallucination metric was read.
- Literature says: [PRELIMINARY] The sources establish generative inference and/or GAN behavior, but do not directly establish a common hallucination benchmark.
- Limitations: Visual similarity and SSIM/Spectra do not prove that a predicted sub-resolution feature existed.
- Relevance to ZIVO: ZIVO should not expose GAN-generated structures as measured data without uncertainty, abstention, or reference-free quality controls.
- Verified: yes for the underlying source pages. Status: PRELIMINARY.

### Fourier ring correlation simplifies image restoration in fluorescence microscopy
- Work record: Sami Koho et al., 2019, Nature Communications. DOI 10.1038/s41467-019-11024-z, URL https://doi.org/10.1038/s41467-019-11024-z
- Code URL: not confirmed on the fetched Crossref page; omitted.
- Core mechanism: FRC estimates effective resolution and enables blind frequency-domain denoising and deconvolution, including single-image and anisotropic-3D extensions.
- Dataset used: Fluorescence microscopy images; specific data names and counts were not read.
- What was measured: Effective resolution, denoising/deconvolution progress, single-image behavior, and 3D anisotropy handling.
- Literature says: [VERIFIED] Crossref metadata and abstract were fetched.
- Limitations: FRC thresholds and split-image independence depend on spatial sampling and noise; it does not separately prove the biological truth of reconstructed features.
- Relevance to ZIVO: Strong resolution metric and a potential training loss/control for scientific-image restoration.
- Verified: yes. Status: VERIFIED.

### Image quality measurements and denoising using Fourier Ring Correlations
- Work record: J. Kaczmar-Michalska et al., 2022, arXiv. arXiv:2201.03992, URL https://arxiv.org/abs/2201.03992
- Code URL: not confirmed on the fetched page; omitted.
- Core mechanism: Defines an analytically differentiable FRC-based loss for U-Net denoising and compares natural/scientific image behavior.
- Dataset used: Google Open Images for natural-image analysis; microscopy/scientific denoising datasets were mentioned without names/splits in the abstract.
- What was measured: U-Net denoising training speed and L1/L2 comparison, plus FRC properties/limitations. Numeric result tables were not read.
- Literature says: [VERIFIED] The arXiv abstract confirms FRC as an effective frequency-domain metric/loss.
- Limitations: FRC loss can bias toward preserving frequency structure while missing absolute intensity or calibration.
- Relevance to ZIVO: Candidate loss/diagnostic for scientific SR/denoise, especially for SEM/TEM and fluorescence frequency fidelity.
- Verified: yes. Status: VERIFIED.

#### What the literature says (uncertainty/evaluation)
Scientific restoration needs evidence beyond PSNR/SSIM. FRC/Fourier-ring methods quantify effective resolution and can support blind denoising/deconvolution; likelihood maps and probabilistic N2V provide alternative uncertainty-related outputs.

#### What the code does (uncertainty/evaluation)
Mohan released TEM code/data and N2V implementations exist, but no verified end-to-end ZIVO uncertainty implementation or public FRC-calibration suite was checked.

#### Inference (uncertainty/evaluation)
ZIVO should report FRC-derived resolution, PSNR/SSIM only as available, downstream task behavior, and coverage/calibration for uncertainty. GAN-generated detail should be visually and structurally controlled and labeled as non-measured when no independent reference exists.

## Gaps and what was not checked

- DFCAN, RCAN-microscopy, ZS-DeconvNet, and the 2026 STEM Noise2Void work were not verified as complete primary sources; candidate-only labels are retained where appropriate.
- Detailed training tables, parameters, FLOPs, PSNR/SSIM, FRC thresholds, and benchmark splits were not read for many works; no values were fabricated.
- SEM and cryo-EM/fluorescence public datasets, licenses, instrument conditions, dose/PSF metadata, and standard train/test splits require dataset-level verification.
- ZIVO-specific hallucination benchmarks and uncertainty calibration coverage were not found in a verified scientific-restoration source and remain to be designed.
- Some code URLs are omitted because the fetched primary page did not confirm a repository; this does not mean no code exists.


