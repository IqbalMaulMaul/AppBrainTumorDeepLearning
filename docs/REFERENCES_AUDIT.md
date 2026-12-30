# References Audit

Audit date: 30 December 2026. Working title: *Comparative Evaluation of Custom Convolutional Neural Network and Pretrained Vision Transformer for Brain Tumor MRI Classification*.

This document is a source and submission-readiness audit, not a manuscript or a finalized bibliography. It does not modify experiments. Candidate identifiers R01-R30 are audit keys; Vancouver citation numbers must later follow the order of first mention in the actual manuscript.

## Verified journal and official template

The official journal is the **Journal of Intelligent Computing and Health Informatics (JICHI)**, published by Universitas Muhammadiyah Semarang; its official site lists print ISSN 2715-6923 and electronic ISSN 2721-9186. The [official author guidelines](https://jurnal.unimus.ac.id/index.php/ICHI/about/submissions) confirm the user's word targets and reference-style targets below. The page labels its guideline update 9 April 2025. The [official template announcement](https://jurnal.unimus.ac.id/index.php/ICHI/announcement/view/117) announces use from volume 6, issue 2, September 2025.

| User target | Live guideline comparison |
|---|---|
| Research article 4,000-8,000 words | Matches |
| Abstract 200-250 words | Matches |
| Introduction 1,000-1,500 words | Matches typical range |
| Conclusion 300-500 words | Matches approximate range |
| 25-40 scientific references; Vancouver numeric; DOI when available | Matches wording, although the journal describes 25-40 as a minimum rather than an unambiguous upper cap |
| At least 70% recent | Matches; the stated interval is **"last 5 to 7 years"**, without exact dates or a single window |

The live page also requires anonymized submission, disclosure statements, appropriate evaluation, and evidence for superiority. Its title convention requests a significance component; an unsupported adjective must not be added merely to fit that convention. These requirements are editorial requirements, not evidence already produced by this project. [Source: official author guidelines](https://jurnal.unimus.ac.id/index.php/ICHI/about/submissions).

### Downloaded source and conflicts

The official site's sidebar links through a JavaScript click action to the [official read-only Overleaf project](https://www.overleaf.com/read/xwqmkqvpdthm#35c20a). Its public source ZIP was downloaded without modifying the project. This is a verified official LaTeX source, not a third-party imitation.

- Archive: [jichi_official_template.zip](../research/journal_template/jichi_official_template.zip), 46,791 bytes.
- SHA-256: `7570943d9409be5c53a8eb781378ce78066c7cf195ad0b45c7d49858c5c4cec7`.
- Extracted source: [template.tex](../research/journal_template/official_source/template.tex), [jichi.cls](../research/journal_template/official_source/jichi.cls), [README.md](../research/journal_template/official_source/README.md), and the supplied example bibliography and figures.
- Source provenance and retrieval notes: [PROVENANCE.md](../research/journal_template/PROVENANCE.md).

Static inspection identifies inconsistencies; none was silently repaired:

| Issue | Evidence in retrieved source | Decision for subsequent authoring |
|---|---|---|
| Typography | README describes Libertinus body/Helvetica headings; class loads both font packages, but section commands do not explicitly select Helvetica; live author page specifies Times New Roman | Record the conflict; do not infer rendered heading fonts or alter the supplied class without resolving precedence |
| Body and front-matter sizes | Class loads 10pt article and sets author 12pt/abstract 9.5pt; live sizes differ | Do not declare exact typographic compliance from source inspection alone |
| Column layout | README describes two columns, while template text says one column and class has no `twocolumn` option | Use actual class behavior as observed; no compile has been performed |
| Abstract | Template says one paragraph of at most 250 words | Compatible with the user's 200-250 target; use the intersection |
| Affiliations | README example includes department, whereas live page requests university-level affiliation | Preserve anonymization for review and resolve final metadata separately |
| Bibliography dependency | Class uses `natbib` numeric sorting/compression and `\bibliographystyle{vancouver}`; no `vancouver.bst` is bundled | This is a TeX dependency to verify during a later build, not a proven compilation failure |
| Example bibliography | Contains demonstrative entries, including `Ilham2025` with `year={0}` | Do not reuse sample references as verified scientific literature |

No TeX engine, BibTeX, or `kpsewhich` was found on PATH by the main audit. No compilation or manuscript production was requested in this first task.

## Verification method and recency budget

Journal-reference metadata were retrieved from publisher-deposited [Crossref records](https://api.crossref.org/) and/or MED/PubMed records exposed by the [Europe PMC REST service](https://europepmc.org/RestfulWebService). Direct PubMed links are given for those records. Official proceedings and primary author-organization pages support conference references. Search engines were used only for discovery and access to indexed official PDF text; third-party bibliographies were not accepted as authoritative metadata.

The saved [reference metadata](../research/reference_metadata_checked.json) contain complete retrieved author lists and MED records, and [Crossref checks](../research/crossref_reference_checks.json) preserve successful secondary DOI checks for the 19 MED journal records after retry. An absent retraction flag in these records is **not** a comprehensive Crossmark/retraction clearance. Candidate inclusion still requires a final full-text, correction, and relevance review. PubMed/DOI verification also does not establish Scopus/WoS indexing; that indexing was not independently audited.

The journal does not specify one exact recency interval. The two calendar-year scenarios below are explicitly provisional interpretations as of 2026, not invented journal rules. They must be recomputed for the actual submission year or editorial clarification; a rolling-date interpretation would have different boundary dates.

| Scenario | Calendar publication years counted | Recent candidates / scientific pool | Meets 70% within this pool? |
|---|---|---:|---|
| Conservative five-year interpretation | 2022-2026 inclusive | 22/30 = 73.3% | Yes |
| Seven-year interpretation | 2020-2026 inclusive | 24/30 = 80.0% | Yes |

Formal publication year is used for the counts, not digits embedded in a DOI or an earlier preprint date. Six conference items have no DOI verified in the checked official metadata; no DOI has been invented. None of the 30 is offered as a preprint-only item. Recent does not mean comparable: task, cohort, partition unit, preprocessing, training regime, and evaluation must match before numerical comparisons are meaningful.

**Quota sensitivity:** 30 entries require at least 21 recent references. Adding two conservatively nonrecent dataset/web citations to the entire reference list gives 22/32 = 68.75%, below the target. Removing the optional older R30 while retaining those two yields 22/31 = 71.0%. Recalculate the ratio on the final list; do not count this audit's guideline links as scientific bibliography entries. Authors' self-citation proportion remains uncheckable until author identities and the final selected list are known.

## Candidate scientific references

Metadata below are checked candidates, not a claim that every paper's methods or conclusions have been fully appraised. Author lists use up to six retrieved names followed by *et al.* where appropriate. Each source link is an inspection target and provenance record, not a finalized Vancouver reference-list layout.

### R01 - 2023

Asiri AA, Shaf A, Ali T, Pasha MA, Aamir M, Irfan M, et al. Advancing Brain Tumor Classification through Fine-Tuned Vision Transformers: A Comparative Study of Pre-Trained Models. Sensors (Basel). 2023;23(18):7913. doi:10.3390/s23187913.

- Verification: Published journal article; MED/PubMed metadata verified via Europe PMC; Crossref metadata also verified.
- Sources: [checked primary metadata/record](https://pubmed.ncbi.nlm.nih.gov/37765970/); [DOI resolver](https://doi.org/10.3390/s23187913).
- Recency: 2022-2026 = **Yes**; 2020-2026 = **Yes**.
- Intended claim: Fine-tuned ViT architectures as directly relevant prior work.
- Limits and selection status: These are fine-tuned models; their reported scores are not a matched baseline for a frozen encoder. Candidate, pending full-text selection.

### R02 - 2024

Hossain S, Chakrabarty A, Gadekallu TR, Alazab M, Piran MJ. Vision Transformers, Ensemble Model, and Transfer Learning Leveraging Explainable AI for Brain Tumor Detection and Classification. IEEE J Biomed Health Inform. 2024;28(3):1261-1272. doi:10.1109/jbhi.2023.3266614.

- Verification: Published journal article; MED/PubMed metadata verified via Europe PMC; Crossref metadata also verified.
- Sources: [checked primary metadata/record](https://pubmed.ncbi.nlm.nih.gov/37043319/); [DOI resolver](https://doi.org/10.1109/jbhi.2023.3266614).
- Recency: 2022-2026 = **Yes**; 2020-2026 = **Yes**.
- Intended claim: MRI classification using CNN transfer learning, ensembles, ViTs, and explainability.
- Limits and selection status: Formal issue year is 2024 despite 2023 in the DOI and online-first history; do not copy its scores as directly comparable. Candidate, pending full-text selection.

### R03 - 2022

Xie Y, Zaccagna F, Rundo L, Testa C, Agati R, Lodi R, et al. Convolutional Neural Network Techniques for Brain Tumor Classification (from 2015 to 2022): Review, Challenges, and Future Perspectives. Diagnostics (Basel). 2022;12(8):1850. doi:10.3390/diagnostics12081850.

- Verification: Published journal article; MED/PubMed metadata verified via Europe PMC; Crossref metadata also verified.
- Sources: [checked primary metadata/record](https://pubmed.ncbi.nlm.nih.gov/36010200/); [DOI resolver](https://doi.org/10.3390/diagnostics12081850).
- Recency: 2022-2026 = **Yes**; 2020-2026 = **Yes**.
- Intended claim: Review of CNN architectures, datasets, validation practices, and remaining translation challenges.
- Limits and selection status: Secondary scientific synthesis; inspect underlying studies before claiming a specific performance advantage. Candidate, pending full-text selection.

### R04 - 2023

Abd El-Wahab BS, Nasr ME, Khamis S, Ashour AS. BTC-fCNN: Fast Convolution Neural Network for Multi-class Brain Tumor Classification. Health Inf Sci Syst. 2023;11(1):3. doi:10.1007/s13755-022-00203-w.

- Verification: Published journal article; MED/PubMed metadata verified via Europe PMC; Crossref metadata also verified.
- Sources: [checked primary metadata/record](https://pubmed.ncbi.nlm.nih.gov/36606077/); [DOI resolver](https://doi.org/10.1007/s13755-022-00203-w).
- Recency: 2022-2026 = **Yes**; 2020-2026 = **Yes**.
- Intended claim: Compact CNN design as related work for a custom CNN baseline.
- Limits and selection status: Its three-class/view-specific experiment differs from this four-class task; no direct ranking is justified. Candidate, pending full-text selection.

### R05 - 2023

Rethemiotaki I. Brain tumour detection from magnetic resonance imaging using convolutional neural networks. Contemp Oncol (Pozn). 2023;27(4):230-241. doi:10.5114/wo.2023.135320.

- Verification: Published journal article; MED/PubMed metadata verified via Europe PMC; Crossref metadata also verified.
- Sources: [checked primary metadata/record](https://pubmed.ncbi.nlm.nih.gov/38405206/); [DOI resolver](https://doi.org/10.5114/wo.2023.135320).
- Recency: 2022-2026 = **Yes**; 2020-2026 = **Yes**.
- Intended claim: CNN model comparisons in a four-category MRI classification setting.
- Limits and selection status: Check original dataset version and partitioning before discussing performance relative to this experiment. Candidate, pending full-text selection.

### R06 - 2023

Rasheed Z, Ma YK, Ullah I, Ghadi YY, Khan MZ, Khan MA, et al. Brain Tumor Classification from MRI Using Image Enhancement and Convolutional Neural Network Techniques. Brain Sci. 2023;13(9):1320. doi:10.3390/brainsci13091320.

- Verification: Published journal article; MED/PubMed metadata verified via Europe PMC; Crossref metadata also verified.
- Sources: [checked primary metadata/record](https://pubmed.ncbi.nlm.nih.gov/37759920/); [DOI resolver](https://doi.org/10.3390/brainsci13091320).
- Recency: 2022-2026 = **Yes**; 2020-2026 = **Yes**.
- Intended claim: CNN MRI classification with image enhancement as a preprocessing comparator.
- Limits and selection status: Enhancement and model-selection protocols differ; this experiment did not test those enhancements. Candidate, pending full-text selection.

### R07 - 2023

Rohini A, Praveen C, Mathivanan SK, Muthukumaran V, Mallik S, Alqahtani MS, et al. Multimodal hybrid convolutional neural network based brain tumor grade classification. BMC Bioinformatics. 2023;24(1):382. doi:10.1186/s12859-023-05518-3.

- Verification: Published journal article; MED/PubMed metadata verified via Europe PMC; Crossref metadata also verified.
- Sources: [checked primary metadata/record](https://pubmed.ncbi.nlm.nih.gov/37817066/); [DOI resolver](https://doi.org/10.1186/s12859-023-05518-3).
- Recency: 2022-2026 = **Yes**; 2020-2026 = **Yes**.
- Intended claim: Transfer learning and customized CNN combinations in brain tumor classification.
- Limits and selection status: The title refers to tumor grade; confirm the actual label task in full text before inclusion. Lower-priority candidate. Candidate, pending full-text selection.

### R08 - 2025

Bouhafra S, El Bahi H. Deep Learning Approaches for Brain Tumor Detection and Classification Using MRI Images (2020 to 2024): A Systematic Review. J Imaging Inform Med. 2025;38(3):1403-1433. doi:10.1007/s10278-024-01283-8.

- Verification: Published journal article; MED/PubMed metadata verified via Europe PMC; Crossref metadata also verified.
- Sources: [checked primary metadata/record](https://pubmed.ncbi.nlm.nih.gov/39349785/); [DOI resolver](https://doi.org/10.1007/s10278-024-01283-8).
- Recency: 2022-2026 = **Yes**; 2020-2026 = **Yes**.
- Intended claim: Recent systematic synthesis of MRI detection/classification studies.
- Limits and selection status: Online publication was 2024; the cited final issue is 2025. Do not count online and issue versions twice. Candidate, pending full-text selection.

### R09 - 2024

Albalawi E, Thakur A, Dorai DR, Bhatia Khan S, Mahesh TR, Almusharraf A, et al. Enhancing brain tumor classification in MRI scans with a multi-layer customized convolutional neural network approach. Front Comput Neurosci. 2024;18:1418546. doi:10.3389/fncom.2024.1418546.

- Verification: Published journal article; MED/PubMed metadata verified via Europe PMC; Crossref metadata also verified.
- Sources: [checked primary metadata/record](https://pubmed.ncbi.nlm.nih.gov/38933391/); [DOI resolver](https://doi.org/10.3389/fncom.2024.1418546).
- Recency: 2022-2026 = **Yes**; 2020-2026 = **Yes**.
- Intended claim: Customized CNNs as a contemporary task-specific baseline family.
- Limits and selection status: Confirm partition unit and independent test design before numerical contextual comparison. Candidate, pending full-text selection.

### R10 - 2024

Rustom F, Moroze E, Parva P, Ogmen H, Yazdanbakhsh A. Deep learning and transfer learning for brain tumor detection and classification. Biol Methods Protoc. 2024;9(1):bpae080. doi:10.1093/biomethods/bpae080.

- Verification: Published journal article; MED/PubMed metadata verified via Europe PMC; Crossref metadata also verified.
- Sources: [checked primary metadata/record](https://pubmed.ncbi.nlm.nih.gov/39659666/); [DOI resolver](https://doi.org/10.1093/biomethods/bpae080).
- Recency: 2022-2026 = **Yes**; 2020-2026 = **Yes**.
- Intended claim: Distinction between training a CNN from scratch and transfer learning.
- Limits and selection status: Published 2024 version supersedes a 2023 bioRxiv preprint; cite only the published version. Candidate, pending full-text selection.

### R11 - 2025

Jayaraman G, Meganathan S, Shah SSM, Anuradha M, Sundararajan RK, Rajakumar R. A hybrid CNN-ViT framework with cross-attention fusion and data augmentation for robust brain tumor classification. Sci Rep. 2025;15(1):45769. doi:10.1038/s41598-025-28636-9.

- Verification: Published journal article; MED/PubMed metadata verified via Europe PMC; Crossref metadata also verified.
- Sources: [checked primary metadata/record](https://pubmed.ncbi.nlm.nih.gov/41318692/); [DOI resolver](https://doi.org/10.1038/s41598-025-28636-9).
- Recency: 2022-2026 = **Yes**; 2020-2026 = **Yes**.
- Intended claim: Recent hybrid CNN-ViT research and cross-attention as a different design direction.
- Limits and selection status: The current study is a comparison of two models, not this hybrid architecture; its robustness wording cannot be imported. Candidate, pending full-text selection.

### R12 - 2025

Sankari C, Jamuna V, Kavitha AR. Hierarchical multi-scale vision transformer model for accurate detection and classification of brain tumors in MRI-based medical imaging. Sci Rep. 2025;15(1):38275. doi:10.1038/s41598-025-23100-0.

- Verification: Published journal article; MED/PubMed metadata verified via Europe PMC; Crossref metadata also verified.
- Sources: [checked primary metadata/record](https://pubmed.ncbi.nlm.nih.gov/41174141/); [DOI resolver](https://doi.org/10.1038/s41598-025-23100-0).
- Recency: 2022-2026 = **Yes**; 2020-2026 = **Yes**.
- Intended claim: Hierarchical ViT methods as recent MRI classification context.
- Limits and selection status: Hierarchical/multi-scale modifications are absent from the present ViT; no novelty or equivalence claim follows. Candidate, pending full-text selection.

### R13 - 2025

Li P, Jin Y, Wang M, Liu F. Sparse transformer and multipath decision tree: a novel approach for efficient brain tumor classification. Sci Rep. 2025;15(1):28915. doi:10.1038/s41598-025-13115-y.

- Verification: Published journal article; MED/PubMed metadata verified via Europe PMC; Crossref metadata also verified.
- Sources: [checked primary metadata/record](https://pubmed.ncbi.nlm.nih.gov/40775255/); [DOI resolver](https://doi.org/10.1038/s41598-025-13115-y).
- Recency: 2022-2026 = **Yes**; 2020-2026 = **Yes**.
- Intended claim: Alternative transformer-based classification approaches.
- Limits and selection status: Sparse attention and decision trees differ from the frozen standard ViT; treat as related work only. Candidate, pending full-text selection.

### R14 - 2025

Das A, Singh S. Few-Shot and Zero-Shot Learning for MRI Brain Tumor Classification Using CLIP and Vision Transformers. Sensors (Basel). 2025;25(23):7341. doi:10.3390/s25237341.

- Verification: Published journal article; MED/PubMed metadata verified via Europe PMC; Crossref metadata also verified.
- Sources: [checked primary metadata/record](https://pubmed.ncbi.nlm.nih.gov/41374716/); [DOI resolver](https://doi.org/10.3390/s25237341).
- Recency: 2022-2026 = **Yes**; 2020-2026 = **Yes**.
- Intended claim: Recent pretrained representation strategies in the same application area.
- Limits and selection status: Few/zero-shot CLIP protocols differ from supervised four-class head training; avoid numerical ranking. Candidate, pending full-text selection.

### R15 - 2024

Tejani AS, Klontzas ME, Gatti AA, Mongan JT, Moy L, Park SH, et al. Checklist for Artificial Intelligence in Medical Imaging (CLAIM): 2024 Update. Radiol Artif Intell. 2024;6(4):e240300. doi:10.1148/ryai.240300.

- Verification: Published journal article; MED/PubMed metadata verified via Europe PMC; Crossref metadata also verified.
- Sources: [checked primary metadata/record](https://pubmed.ncbi.nlm.nih.gov/38809149/); [DOI resolver](https://doi.org/10.1148/ryai.240300).
- Recency: 2022-2026 = **Yes**; 2020-2026 = **Yes**.
- Intended claim: Transparent reporting of medical-image AI data partitions, models, and evaluation.
- Limits and selection status: A reporting guideline does not certify clinical validity or repair missing patient identifiers. Candidate, pending full-text selection.

### R16 - 2024

Collins GS, Moons KGM, Dhiman P, Riley RD, Beam AL, Van Calster B, et al. TRIPOD+AI statement: updated guidance for reporting clinical prediction models that use regression or machine learning methods. BMJ. 2024;385:e078378. doi:10.1136/bmj-2023-078378.

- Verification: Published journal article; MED/PubMed metadata verified via Europe PMC; Crossref metadata also verified.
- Sources: [checked primary metadata/record](https://pubmed.ncbi.nlm.nih.gov/38626948/); [DOI resolver](https://doi.org/10.1136/bmj-2023-078378).
- Recency: 2022-2026 = **Yes**; 2020-2026 = **Yes**.
- Intended claim: Reporting of prediction-model development, validation, and uncertainty.
- Limits and selection status: Applicability is supplementary to CLAIM; linked correction must be consulted before checklist use. Candidate, pending full-text selection.

### R17 - 2024

Maier-Hein L, Reinke A, Godau P, Tizabi MD, Buettner F, Christodoulou E, et al. Metrics reloaded: recommendations for image analysis validation. Nat Methods. 2024;21(2):195-212. doi:10.1038/s41592-023-02151-z.

- Verification: Published journal article; MED/PubMed metadata verified via Europe PMC; Crossref metadata also verified.
- Sources: [checked primary metadata/record](https://pubmed.ncbi.nlm.nih.gov/38347141/); [DOI resolver](https://doi.org/10.1038/s41592-023-02151-z).
- Recency: 2022-2026 = **Yes**; 2020-2026 = **Yes**.
- Intended claim: Task-appropriate choice and reporting of image-analysis evaluation metrics.
- Limits and selection status: Use for metric justification, not evidence that existing outputs include all required metrics. Candidate, pending full-text selection.

### R18 - 2024

Reinke A, Tizabi MD, Baumgartner M, Eisenmann M, Heckmann-Nötzel D, Kavur AE, et al. Understanding metric-related pitfalls in image analysis validation. Nat Methods. 2024;21(2):182-194. doi:10.1038/s41592-023-02150-0.

- Verification: Published journal article; MED/PubMed metadata verified via Europe PMC; Crossref metadata also verified.
- Sources: [checked primary metadata/record](https://pubmed.ncbi.nlm.nih.gov/38347140/); [DOI resolver](https://doi.org/10.1038/s41592-023-02150-0).
- Recency: 2022-2026 = **Yes**; 2020-2026 = **Yes**.
- Intended claim: Metric interpretation, validation pitfalls, and limitations of single summary scores.
- Limits and selection status: Published journal article, not its earlier arXiv version; metric recommendations still need task-specific application. Candidate, pending full-text selection.

### R19 - 2023

Kapoor S, Narayanan A. Leakage and the reproducibility crisis in machine-learning-based science. Patterns (N Y). 2023;4(9):100804. doi:10.1016/j.patter.2023.100804.

- Verification: Published journal article; MED/PubMed metadata verified via Europe PMC; Crossref metadata also verified.
- Sources: [checked primary metadata/record](https://pubmed.ncbi.nlm.nih.gov/37720327/); [DOI resolver](https://doi.org/10.1016/j.patter.2023.100804).
- Recency: 2022-2026 = **Yes**; 2020-2026 = **Yes**.
- Intended claim: Data leakage taxonomy and reproducibility safeguards.
- Limits and selection status: General methodological evidence; does not establish that this dataset has patient overlap. Candidate, pending full-text selection.

### R20 - 2022

Varoquaux G, Cheplygina V. Machine learning for medical imaging: methodological failures and recommendations for the future. npj Digital Medicine. 2022;5(1):48. doi:10.1038/s41746-022-00592-y.

- Verification: Published journal/conference paper; publisher-deposited Crossref metadata verified.
- Sources: [checked primary metadata/record](https://api.crossref.org/works/10.1038/s41746-022-00592-y); [DOI resolver](https://doi.org/10.1038/s41746-022-00592-y).
- Recency: 2022-2026 = **Yes**; 2020-2026 = **Yes**.
- Intended claim: Medical-image dataset bias, independence of evaluation, and limits of benchmark gains.
- Limits and selection status: Supports cautious interpretation; does not prove that any particular untested failure occurred here. Candidate, pending full-text selection.

### R21 - 2022

Kumar A, Raghunathan A, Jones R, Ma T, Liang P. Fine-Tuning can Distort Pretrained Features and Underperform Out-of-Distribution. In: International Conference on Learning Representations; 2022.

- Verification: Published conference paper; Official OpenReview PDF indexed text verified title, authors, and ICLR2022 publication; direct page/API returned browser verification/HTTP403; official ICLR2022 download list independently confirms accepted title..
- Sources: [checked primary metadata/record](https://openreview.net/pdf?id=UYneFzXSJWh); DOI not verified in the checked official record.
- Recency: 2022-2026 = **Yes**; 2020-2026 = **Yes**.
- Intended claim: Definition of linear probing versus full fine-tuning and the importance of transfer protocol.
- Limits and selection status: Its out-of-distribution findings do not establish that the present frozen encoder is more robust. Candidate, pending full-text selection.

### R22 - 2022

Park N, Kim S. How Do Vision Transformers Work? In: International Conference on Learning Representations; 2022.

- Verification: Published conference paper; Official OpenReview PDF indexed text verified title, authors, and ICLR2022 publication; direct page/API unavailable behind browser verification/HTTP403..
- Sources: [checked primary metadata/record](https://openreview.net/pdf?id=D78Go4hVcxO); DOI not verified in the checked official record.
- Recency: 2022-2026 = **Yes**; 2020-2026 = **Yes**.
- Intended claim: Mechanistic differences and complementary behavior of convolution and self-attention.
- Limits and selection status: General architecture analysis, not evidence of superior performance on this dataset. Candidate, pending full-text selection.

### R23 - 2021

Dosovitskiy A, Beyer L, Kolesnikov A, Weissenborn D, Zhai X, Unterthiner T, et al. An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale. In: International Conference on Learning Representations; 2021.

- Verification: Published conference paper; Primary author organization publication page and ICLR2021 listing verified; direct OpenReview page browser verification prevented a fresh full-text fetch..
- Sources: [checked primary metadata/record](https://research.google/pubs/an-image-is-worth-16x16-words-transformers-for-image-recognition-at-scale/); DOI not verified in the checked official record.
- Recency: 2022-2026 = **No**; 2020-2026 = **Yes**.
- Intended claim: Original ViT patch-token architecture and pretraining/transfer context.
- Limits and selection status: The 2020 arXiv date is not the formal ICLR2021 year; large-scale pretraining advantages are not isolated by this experiment. Candidate, pending full-text selection.

### R24 - 1998

Lecun Y, Bottou L, Bengio Y, Haffner P. Gradient-based learning applied to document recognition. Proceedings of the IEEE. 1998;86(11):2278-2324. doi:10.1109/5.726791.

- Verification: Published journal/conference paper; publisher-deposited Crossref metadata verified.
- Sources: [checked primary metadata/record](https://api.crossref.org/works/10.1109/5.726791); [DOI resolver](https://doi.org/10.1109/5.726791).
- Recency: 2022-2026 = **No**; 2020-2026 = **No**.
- Intended claim: Foundational convolutional feature learning.
- Limits and selection status: Historical theory only; unrelated document-recognition accuracy is not evidence for MRI performance. Candidate, pending full-text selection.

### R25 - 2017

Vaswani A, Shazeer N, Parmar N, Uszkoreit J, Jones L, Gomez AN, et al. Attention Is All You Need. In: Advances in Neural Information Processing Systems. 2017;30.

- Verification: Published conference paper; official proceedings title, author order, venue and year verified.
- Sources: [checked primary metadata/record](https://proceedings.neurips.cc/paper/2017/hash/3f5ee243547dee91fbd053c1c4a845aa-Abstract.html); DOI not verified in the checked official record.
- Recency: 2022-2026 = **No**; 2020-2026 = **No**.
- Intended claim: Scaled dot-product attention and transformer theoretical background.
- Limits and selection status: Original language-model architecture is not the experimental vision backbone; include only equations actually used. Candidate, pending full-text selection.

### R26 - 2015

Ioffe S, Szegedy C. Batch Normalization: Accelerating Deep Network Training by Reducing Internal Covariate Shift. In: Proceedings of the 32nd International Conference on Machine Learning. PMLR. 2015;37:448-456.

- Verification: Published conference paper; official PMLR metadata verified.
- Sources: [checked primary metadata/record](https://proceedings.mlr.press/v37/ioffe15.html); DOI not verified in the checked official record.
- Recency: 2022-2026 = **No**; 2020-2026 = **No**.
- Intended claim: Batch normalization used in the custom CNN.
- Limits and selection status: Its historical explanatory terminology is not a measured mechanism of the current result. Candidate, pending full-text selection.

### R27 - 2019

Loshchilov I, Hutter F. Decoupled Weight Decay Regularization. In: International Conference on Learning Representations; 2019.

- Verification: Published conference paper; official OpenReview PDF indexed text verifies title, authors and ICLR2019 year; direct page/API browser verification/HTTP403. Do not substitute the earlier arXiv year..
- Sources: [checked primary metadata/record](https://openreview.net/pdf?id=Bkg6RiCqY7); DOI not verified in the checked official record.
- Recency: 2022-2026 = **No**; 2020-2026 = **No**.
- Intended claim: AdamW optimizer and decoupled weight decay in the recorded training configuration.
- Limits and selection status: The optimizer paper does not justify an untested convergence or superiority claim for this experiment. Candidate, pending full-text selection.

### R28 - 2015

Cheng J, Huang W, Cao S, Yang R, Yang W, Yun Z, et al. Enhanced Performance of Brain Tumor Classification via Tumor Region Augmentation and Partition. PLOS ONE. 2015;10(10):e0140381. doi:10.1371/journal.pone.0140381.

- Verification: Published journal/conference paper; publisher-deposited Crossref metadata verified.
- Sources: [checked primary metadata/record](https://api.crossref.org/works/10.1371/journal.pone.0140381); [DOI resolver](https://doi.org/10.1371/journal.pone.0140381).
- Recency: 2022-2026 = **No**; 2020-2026 = **No**.
- Intended claim: Original tumor-MRI classification work associated with the figshare source dataset.
- Limits and selection status: It is one upstream source, not proof that every image in the Kaggle mixture came from this cohort. Candidate, pending full-text selection.

### R29 - 2021

Yagis E, Atnafu SW, García Seco de Herrera A, Marzi C, Scheda R, Giannelli M, et al. Effect of data leakage in brain MRI classification using 2D convolutional neural networks. Scientific Reports. 2021;11(1):22544. doi:10.1038/s41598-021-01681-w.

- Verification: Published journal/conference paper; publisher-deposited Crossref metadata verified.
- Sources: [checked primary metadata/record](https://api.crossref.org/works/10.1038/s41598-021-01681-w); [DOI resolver](https://doi.org/10.1038/s41598-021-01681-w).
- Recency: 2022-2026 = **No**; 2020-2026 = **Yes**.
- Intended claim: Subject-level versus slice-level leakage in brain MRI evaluation.
- Limits and selection status: The experiments concern neurological disease datasets rather than this exact four-class tumor mixture; use the methodological principle only. Candidate, pending full-text selection.

### R30 - 2016

He K, Zhang X, Ren S, Sun J. Deep Residual Learning for Image Recognition. 2016 IEEE Conference on Computer Vision and Pattern Recognition (CVPR). 2016:770-778. doi:10.1109/cvpr.2016.90.

- Verification: Published journal/conference paper; publisher-deposited Crossref metadata verified.
- Sources: [checked primary metadata/record](https://api.crossref.org/works/10.1109/cvpr.2016.90); [DOI resolver](https://doi.org/10.1109/cvpr.2016.90).
- Recency: 2022-2026 = **No**; 2020-2026 = **No**.
- Intended claim: Historical residual CNN design in the comparison literature.
- Limits and selection status: Optional background only: the implemented custom CNN is not ResNet. Remove if this claim is not needed. Candidate, pending full-text selection.

## Corrections, versions, and exclusions

- **R02:** Cite the IEEE final issue as 2024; the DOI contains 2023. This is not a second independent paper or evidence of a 2023 issue date.
- **R04:** The DOI suffix contains 2022; the indexed publication is 2023.
- **R08:** Online-first 30 September 2024; final journal issue 2025, volume 38, pages 1403-1433. Either explicitly identified convention can be used consistently; the recency outcome is unchanged here.
- **R10:** Crossref identifies a preprint relation to `10.1101/2023.04.10.536226`. Prefer the published 2024 article and do not count both versions.
- **R16:** The TRIPOD+AI statement has an [indexed correction](https://pubmed.ncbi.nlm.nih.gov/38636956/), DOI [10.1136/bmj.q902](https://doi.org/10.1136/bmj.q902). The main statement is DOI `10.1136/bmj-2023-078378`; the correction is not a second candidate counted toward the quota. Consult the corrected version before applying its checklist.
- **R17-R18:** Journal publication is 2024 despite 2023 in each DOI. Use published Nature Methods versions instead of earlier preprints.
- **R23:** ViT's initial preprint is from 2020; formal conference publication is ICLR 2021. **R27:** AdamW's earlier preprint does not replace its ICLR 2019 year.
- **R07 and R30:** Lower-priority candidates. R07 needs task-label verification; R30 is removable historical context rather than a citation required to describe the actual implementation.
- Do not copy numerical results, dataset counts, clinical claims, or novelty claims from abstracts alone. High reported accuracy is not itself a reason to include a study.
- Papers with unclear bibliographic identity, unattributed web summaries, unverified DOIs, and the template's sample bibliography were not promoted into verified candidates.

## Dataset source, citation, and license audit

The experiment identifies `masoudnickparvar/brain-tumor-mri-dataset`. The [official Kaggle record](https://www.kaggle.com/datasets/masoudnickparvar/brain-tumor-mri-dataset) and its [public official metadata endpoint](https://www.kaggle.com/api/v1/datasets/view/masoudnickparvar/brain-tumor-mri-dataset) were inspected; the latter response is preserved in [dataset_metadata_checked.json](../research/dataset_metadata_checked.json).

| Field | Verified current record | Consequence |
|---|---|---|
| Title / creator | Brain Tumor MRI Dataset / Masoud Nickparvar | Cite the named Kaggle dataset record, uploader, accessed version/date, and URL |
| License displayed by Kaggle API | Attribution 4.0 International (CC BY 4.0) | Record this as the current Kaggle record's declared license; upstream rights still need provenance review |
| Updated timestamp | 2026-02-13T19:25:36.413Z | This identifies current metadata, not proof of the exact notebook download version |
| Description total | 7,200 images, four classes; 1,400 training + 400 testing per class | Agrees with the notebook's 5,600/1,600 raw counts reported by the main audit; historical 7,023 counts must not be substituted |
| Version notes | API `currentVersionNumber = 2`; description reports duplicate removal, balancing, and overlap removal | Dataset-author statements are not independently established patient-disjointness; current metadata cannot prove which image release was trained |
| Sources named by uploader | Figshare, SARTAJ, and Br35H; no-tumor images attributed to Br35H | Cite the actual Kaggle mixture; do not describe it as a single patient cohort or the unmodified Figshare dataset |

A provisional citation for the **currently accessed record**, outside the 30-paper pool, is: Nickparvar M. Brain Tumor MRI Dataset [dataset]. Kaggle; version 2; 2026 [cited 2026 Dec 30]. Available from the linked Kaggle record. This must not be presented as the experiment's exact version until provenance is matched. No dataset DOI was verified in the Kaggle metadata.

The official [Figshare article metadata](https://api.figshare.com/v2/articles/1512427) were also inspected and saved as [figshare_metadata_checked.json](../research/figshare_metadata_checked.json). They identify Jun Cheng and current version 8, DOI [10.6084/m9.figshare.1512427.v8](https://doi.org/10.6084/m9.figshare.1512427.v8), published/updated timestamp 21 December 2024. The API's license name and URL fields were null at retrieval, so this audit does not invent an upstream license. R28 is a verified related source-paper citation; it does not replace a versioned dataset citation. Independent SARTAJ/Br35H source licenses and exact contributions to the downloaded experiment were not fully audited.

The saved baseline reports post-cleaning 5,429 training-pool and 1,584 testing images, then 4,343/1,086 train/validation splitting. These are experiment-specific counts and must remain distinct from current public dataset totals. Patient identifiers, acquisition institutions, ethics provenance, patient-level independence, and exact downloaded version remain unresolved by the available record. The final data-availability statement needs the exact source URL, known version or retrieval date, class counts at each stage, cleaning decisions, and honest limits; this audit does not grant an ethics exemption.

## Finalization gates for the later manuscript task

1. Retain only references that support an explicit manuscript claim; read selected full texts and check official corrections/retractions immediately before submission.
2. Separate frozen-encoder linear probing from full fine-tuning. Distinguish classification from segmentation, tumor grade/molecular status, and hybrid architectures.
3. Compare literature metrics contextually unless datasets, versions, splits, and evaluation units truly match. The recorded single-run result cannot establish significance or patient-level/clinical generalization.
4. Confirm the submission-year recency window, compute `ceil(0.70 * final reference count)`, and recheck the ratio after adding dataset citations or removing candidates.
5. Apply Vancouver numbering only after the manuscript is written; preserve checked DOI and author metadata. Audit self-citation after author identities are supplied.
6. Resolve official template conflicts and compile dependencies at the later authoring/build stage. Do not alter experimental artifacts or manufacture missing journal-required evidence to achieve formatting compliance.
