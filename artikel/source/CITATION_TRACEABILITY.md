# Citation traceability for the partial manuscript

Verified 30 December 2026. Scope: Introduction, Preliminaries and Methodology only. This is a claim ledger, not a declaration of clinical validity or journal compliance. Citation keys are stable; Vancouver numbers are assigned by first citation in the manuscript. Paragraph identifiers below match the traceability comments in the three editable section files.

## Verification and use rules

Bibliographic identities were checked against the previously retrieved primary metadata in [reference_metadata_checked.json](../../research/reference_metadata_checked.json) and [crossref_reference_checks.json](../../research/crossref_reference_checks.json). Original article text was newly consulted through the URLs and locations below. An accessible abstract is explicitly distinguished from accessible full text. Full-text access means that the relevant original sections were inspected, not that every assertion in an article was independently validated. Indexed PDF extraction was usable where direct HTML returned a challenge. No secondary article summary establishes a scientific claim here.

The scholarly pool below has 19 candidates, of which 13 have formal publication years 2022–2026 and 15 have years 2020–2026. These are candidate-pool counts, not the final cited-list recency ratio. Four additional entries are technical/data references. Count only actually cited entries when evaluating a final journal bibliography; undated documentation is not automatically recent. The partial draft need not already satisfy the final 25–40-reference target. No DOI was invented for a conference or web source.

Every summary is a restricted claim menu in original wording. Do not import another study's accuracy, causal explanation, clinical usefulness, novelty, or robustness claim. A literature citation does not establish the project configuration; source code, checkpoints and archived outputs establish it. The current project has no established patient-independent split, external cohort, calibration study, or clinical validation.

## Primary MRI classification studies

### C01 — `asiri2023vit` (R01)

**Allowed claim (41 words).** Asiri and colleagues evaluated five pretrained vision-transformer configurations for MRI image classification into glioma, meningioma, pituitary and no-tumor categories. Their approach combined pretrained representations with adapted classification layers. Its architecture choices, data partition and adaptation details differ from the present comparison.

- **Access:** original publisher full-text HTML; [MDPI article](https://www.mdpi.com/1424-8220/23/18/7913).
- **Locations:** Sections 2.1–2.3; in particular Section 2.3.4 and Table 2 for the R50-ViT-L16 head and trainable/nontrainable parameter accounting; Sections 2.3.5–2.3.9 for variants.
- **Bibliographic identity:** Asiri AA, Shaf A, Ali T, Pasha MA, Aamir M, Irfan M, et al. Sensors. 2023;23(18):7913. DOI `10.3390/s23187913`.
- **Restriction:** the title uses “fine-tuned,” but the inspected R50-ViT-L16 description has a large nontrainable backbone and adapted layers. Do not label all their encoders fully unfrozen, or contrast the paper with this project as proven full-encoder fine-tuning. Do not adopt its clinical assertions or numerical results.
- **Draft mapping:** Introduction related work; see the actual draft citation map below.

### C02 — `hossain2024vit` (R02)

**Allowed claim (41 words).** Hossain and colleagues investigated MRI tumor classification with several established CNN transfer-learning architectures, an ensemble derived from selected models, and vision transformers. They also applied explainability methods. This provides an example of comparing multiple representation and adaptation strategies within one application.

- **Access:** **abstract only** from the original indexed MED record, newly read from the saved Europe PMC record; [PubMed record](https://pubmed.ncbi.nlm.nih.gov/37043319/) and [publisher DOI](https://doi.org/10.1109/JBHI.2023.3266614). Publisher full text was not accessed.
- **Location:** abstract, description of evaluated CNNs, IVX16, explainable AI and ViT comparison.
- **Bibliographic identity:** Hossain S, Chakrabarty A, Gadekallu TR, Alazab M, Piran MJ. IEEE J Biomed Health Inform. **2024**;28(3):1261–1272. DOI `10.1109/jbhi.2023.3266614`.
- **Restriction:** no claims about patient grouping, exact transformer adaptation, augmentation, clinical validity or detailed methods. The final issue year is 2024, despite 2023 in the DOI. No accuracy is used.
- **Draft mapping:** Introduction related work; see the actual draft citation map below.

### C03 — `abdelwahab2023btcfcnn` (R04)

**Allowed claim (42 words).** Abd El-Wahab and colleagues developed BTC-fCNN, a compact convolutional architecture for three tumor categories in MRI images. Their study considered multiple imaging views and training variants, including transfer across successive cross-validation folds. This task and evaluation procedure differ from four-category held-out classification.

- **Access:** original publisher full-text HTML; [Springer article](https://link.springer.com/article/10.1007/s13755-022-00203-w).
- **Locations:** Methodology, Brain Tumor Dataset, Traditional Convolution Neural Network, and model cases; abstract corroborates 13-layer design.
- **Bibliographic identity:** Abd El-Wahab BS, Nasr ME, Khamis S, Ashour AS. Health Inf Sci Syst. **2023**;11(1):3. DOI `10.1007/s13755-022-00203-w`.
- **Restriction:** three tumor classes without a no-tumor class. Internal transfer between folds is not equivalent to an independently trained held-out evaluation. Do not import clinical or efficiency claims, or rank its scores against project scores.
- **Draft mapping:** Introduction custom-CNN related work; see the actual draft citation map below.

### C04 — `rasheed2023enhancement` (R06)

**Allowed claim (42 words).** Rasheed and colleagues studied a CNN pipeline that combines MRI image enhancement with classification into four categories. Their preprocessing includes Gaussian-blur-based sharpening and contrast-limited adaptive histogram equalization. Comparisons with pretrained CNN architectures illustrate that preprocessing and training choices accompany the architectural comparison.

- **Access:** original publisher full-text HTML; [MDPI article](https://www.mdpi.com/2076-3425/13/9/1320).
- **Locations:** Section 3 Materials and Methods, especially preprocessing and proposed model; Figure 1 and image-enhancement flow; Section 4 model comparisons.
- **Bibliographic identity:** Rasheed Z, Ma YK, Ullah I, Ghadi YY, Khan MZ, Khan MA, et al. Brain Sci. 2023;13(9):1320. DOI `10.3390/brainsci13091320`.
- **Restriction:** this project did not implement those enhancement operations. The paper's claims of generalization and clinical value are not transferred to this manuscript. Do not copy its reported scores or its broad clinical statements.
- **Draft mapping:** Introduction protocol diversity; see the actual draft citation map below.

### C05 — `albalawi2024customcnn` (R09)

**Allowed claim (37 words).** Albalawi and colleagues investigated a customized multilayer CNN for MRI classification using glioma, meningioma, pituitary and no-tumor categories. The study describes preprocessing, augmentation and architecture design. It provides a recent example of a task-specific convolutional baseline family.

- **Access:** original publisher full-text HTML; [Frontiers article](https://www.frontiersin.org/journals/computational-neuroscience/articles/10.3389/fncom.2024.1418546/full).
- **Locations:** Sections 3.1 Dataset description, 3.2 Proposed architecture and 4 Experimentation and results.
- **Bibliographic identity:** Albalawi E, Thakur A, Dorai DR, Bhatia Khan S, Mahesh TR, Almusharraf A, et al. Front Comput Neurosci. 2024;18:1418546. DOI `10.3389/fncom.2024.1418546`.
- **Restriction:** dataset narrative and Table 2 have inconsistent counts. Its broad claims about detection, location, grade, novelty and clinical benefit are unnecessary here and are not adopted. Cite only the narrow architecture/task description, without numerical performance comparison.
- **Draft mapping:** Introduction custom CNN context; see the actual draft citation map below.

### C06 — `rustom2024transfer` (R10)

**Allowed claim (42 words).** Rustom and colleagues investigated AlexNet-based brain MRI classification with an additional transfer stage using camouflage-animal images. They analyzed T1- and T2-weighted datasets separately and described patient-wise partitioning. Their glioma-subtype and normal-image labels differ from the four-category labels used in the present experiment.

- **Access:** published original full-text PDF held by PMC, accessible through indexed PDF extraction; [published PMC PDF](https://pmc.ncbi.nlm.nih.gov/articles/PMC11631523/pdf/#page=2), [OUP article](https://academic.oup.com/biomethods/article/9/1/bpae080/7903126).
- **Locations:** Methods, Building datasets for neural network training (pp.2–3), and Training neural networks on datasets (p.4); Table 1 final row identifies the ImageNet baseline and camouflage transfer.
- **Bibliographic identity:** Rustom F, Moroze E, Parva P, Ogmen H, Yazdanbakhsh A. Biol Methods Protoc. 2024;9(1):bpae080. DOI `10.1093/biomethods/bpae080`.
- **Restriction:** the previous audit's intended “scratch versus transfer” description is **not supported** for this paper's own experiment. It compares an ImageNet-initialized AlexNet baseline with additional camouflage transfer. Its labels include astrocytoma, oligoastrocytoma, oligodendroglioma and normal; these are not this project's tumor categories. Cite the published article, not its earlier preprint.
- **Draft mapping:** Introduction transfer-protocol diversity; see the actual draft citation map below.

### C07 — `jayaraman2025hybrid` (R11)

**Allowed claim (42 words).** Jayaraman and colleagues proposed CAFNet, a hybrid brain MRI classifier that combines convolutional and transformer representations through cross-attention fusion. Their study also examines standalone and transfer-learning alternatives. This hybrid design is a different research direction from evaluating two separately trained model configurations.

- **Access:** original publisher full-text PDF through indexed extraction; [Nature PDF](https://www.nature.com/articles/s41598-025-28636-9.pdf#page=2), [publisher article](https://www.nature.com/articles/s41598-025-28636-9).
- **Locations:** Major contributions and Materials and methods; Proposed model; ViT with Cross-Attention fusion; Mathematical formulation of cross-attention fusion.
- **Bibliographic identity:** Jayaraman G, Meganathan S, Shah SSM, Anuradha M, Sundararajan RK, Rajakumar R. Sci Rep. 2025;15(1):45769. DOI `10.1038/s41598-025-28636-9`.
- **Restriction:** no inference that this project includes cross-attention fusion. No adoption of its robustness, external-validation, significance, novelty or clinical claims. This ledger verifies the described model direction, not every reported validation assertion.
- **Draft mapping:** optional Introduction current hybrid context; see the actual draft citation map below.

## Evaluation and reporting sources

### C08 — `tejani2024claim` (R15)

**Allowed claim (45 words).** The CLAIM 2024 update recommends transparent reporting of imaging-AI study design, data sources, inclusion criteria, partition procedures, model architecture and training. It distinguishes internal testing from external testing and asks authors to specify the level at which data are split, including patient or image level.

- **Access:** original publisher full-text PDF; [RSNA PDF](https://pubs.rsna.org/doi/pdf/10.1148/ryai.240300).
- **Locations:** p.1 Key Features; p.2 Abstract and Methods guidance; checklist on pp.3–4, especially items 7–16, 20–35 and 38–43.
- **Bibliographic identity:** Tejani AS, Klontzas ME, Gatti AA, Mongan JT, Moy L, Park SH, et al. Radiol Artif Intell. 2024;6(4):e240300. DOI `10.1148/ryai.240300`.
- **Restriction:** CLAIM is a reporting guideline, explicitly not a scoring system. Do not claim complete adherence, clinical certification, or that transparent reporting fixes absent patient IDs.
- **Draft mapping:** Introduction rationale and Methodology transparency; see the actual draft citation map below.

### C09 — `maierhein2024metrics` (R17)

**Allowed claim (41 words).** Metrics Reloaded recommends choosing validation metrics according to the actual image-analysis problem, data properties and intended interest. Its multiclass decision guide recommends reporting the complete confusion matrix in addition to selected summary metrics. Metric choice therefore requires an explicit task-specific rationale.

- **Access:** full publisher-formatted article on a coauthor's site; [author-hosted PDF](https://www.mauricioreyes.me/Publications/MaierNatureMethods2024.pdf#page=1), [publisher identity](https://doi.org/10.1038/s41592-023-02151-z).
- **Locations:** main text Problem fingerprint/metric selection; Extended Data Figure 2, note 1 (whole confusion matrix); Figure 1 for aggregation/hierarchical-data pitfalls.
- **Bibliographic identity:** Maier-Hein L, Reinke A, Godau P, Tizabi MD, Buettner F, Christodoulou E, et al. Nat Methods. **2024**;21(2):195–212. DOI `10.1038/s41592-023-02151-z`.
- **Restriction:** this source does **not** establish that accuracy plus macro-F1 is a universally sufficient or guideline-optimal set. Macroaveraging gives equal class contribution by definition; its use here is a project reporting choice, not an unqualified Metrics Reloaded prescription.
- **Draft mapping:** Introduction comparison rationale and Preliminaries metric interpretation; see the actual draft citation map below.

### C10 — `reinke2024pitfalls` (R18)

**Allowed claim (41 words).** Reinke and colleagues organize metric-related pitfalls in image-analysis validation, including mismatches between a metric and the task, failure to consider data properties, and aggregation issues. Their examples show why a favorable single summary score can fail to describe relevant errors adequately.

- **Access:** accepted original article manuscript held by PMC, full-text indexed PDF; [published-article manuscript PDF](https://pmc.ncbi.nlm.nih.gov/articles/PMC11181963/pdf/#page=2).
- **Locations:** taxonomy P2/P3; Figure 5(a) for class-imbalance example; metric selection and aggregation sections. Use PMC11181963, not the separate earlier preprint PMC10029046.
- **Bibliographic identity:** Reinke A, Tizabi MD, Baumgartner M, Eisenmann M, Heckmann-Nötzel D, Kavur AE, et al. Nat Methods. **2024**;21(2):182–194. DOI `10.1038/s41592-023-02150-0`.
- **Restriction:** no claim that one metric remedies all limitations, or that this manuscript has measured calibration. Their examples are explanatory, not new results about the project.
- **Draft mapping:** Introduction and Preliminaries evaluation caveats; see the actual draft citation map below.

### C11 — `kapoor2023leakage` (R19)

**Allowed claim (42 words).** Kapoor and Narayanan describe multiple forms of leakage in machine-learning-based scientific studies, including duplicate examples and nonindependence between training and testing. Their taxonomy emphasizes that clean numerical evaluation requires a defensible relationship between the test distribution and the scientific claim being made.

- **Access:** original published full-text PDF held by PMC; [PMC PDF](https://pmc.ncbi.nlm.nih.gov/articles/PMC10499856/pdf/#page=2).
- **Locations:** Toward a solution: A taxonomy of data leakage; L1.4 Duplicates; L3.2 Nonindependence between train and test; model info sheets.
- **Bibliographic identity:** Kapoor S, Narayanan A. Patterns. 2023;4(9):100804. DOI `10.1016/j.patter.2023.100804`.
- **Restriction:** exact-file checks and patient grouping answer different questions. The source does not prove leakage occurred in this project. Do not import the paper's unrelated civil-war case-study results.
- **Draft mapping:** Introduction and Methodology split/deduplication limits; see the actual draft citation map below.

### C12 — `varoquaux2022failures` (R20)

**Allowed claim (44 words).** Varoquaux and Cheplygina examine methodological failures in medical-image machine learning, including dataset bias, unreliable comparisons and evaluation errors. They stress that assessment should match the population and application of interest. Improvements on a research benchmark alone do not establish clinical relevance or transferable performance.

- **Access:** original publisher full-text PDF through indexed extraction; [Nature PDF](https://www.nature.com/articles/s41746-022-00592-y.pdf#page=6).
- **Locations:** Data, an imperfect window on the clinic; Dataset bias; Evaluations that miss the target; Evaluation error is often larger than algorithmic improvements; Conclusions.
- **Bibliographic identity:** Varoquaux G, Cheplygina V. npj Digit Med. 2022;5(1):48. DOI `10.1038/s41746-022-00592-y`.
- **Restriction:** methodological perspective/analysis, not a primary brain-tumor model comparison. Do not use it as evidence that a particular untested bias was observed in this dataset.
- **Draft mapping:** Introduction bounded inference and Methodology evaluation scope; see the actual draft citation map below.

### C13 — `yagis2021leakage` (R29)

**Allowed claim (44 words).** Yagis and colleagues experimentally compared subject-level and slice-level partitioning for two-dimensional CNN classification of brain MRI in Alzheimer and Parkinson disease datasets. Their results demonstrate the risk of inflated evaluation when correlated slices from the same subject can appear across training and test partitions.

- **Access:** original published full-text PDF held by PMC; [PMC PDF](https://pmc.ncbi.nlm.nih.gov/articles/PMC8604922/pdf/#page=1).
- **Locations:** Discussion; Materials and methods, datasets and cross-validation; conclusion immediately before Methods (p.5).
- **Bibliographic identity:** Yagis E, Atnafu SW, García Seco de Herrera A, Marzi C, Scheda R, Giannelli M, et al. Sci Rep. 2021;11(1):22544. DOI `10.1038/s41598-021-01681-w`.
- **Restriction:** these are neurodegenerative-disease tasks, not the present tumor dataset. No numerical inflation factor or claim of demonstrated project leakage is transferred. Patient independence remains unknown here.
- **Draft mapping:** Introduction and Methodology patient-group limitation; see the actual draft citation map below.

## Foundations used by the actual models

### C14 — `lecun1998gradient` (R24)

**Allowed claim (44 words).** LeCun and colleagues describe convolutional networks through local receptive fields, shared weights and spatial subsampling. Reusing learned filters across image locations supports feature extraction without assigning an unrelated parameter to every position. This historical architecture description motivates the vocabulary used for the custom CNN.

- **Access:** original author-hosted manuscript PDF; [Bottou publication page](https://bottou.org/papers/lecun-98h), [PDF](https://leon.bottou.org/publications/pdf/ieee-1998.pdf). PDF text extraction was garbled; Section II.A was visually inspected on manuscript p.6.
- **Locations:** Section II.A Convolutional Networks, manuscript pp.6–7. Local copy for visual inspection: [author PDF](../../research/literature/lecun1998_author_copy.pdf).
- **Bibliographic identity:** LeCun Y, Bottou L, Bengio Y, Haffner P. Proc IEEE. 1998;86(11):2278–2324. DOI `10.1109/5.726791`.
- **Restriction:** historical document recognition, not an MRI performance reference. The project's ReLU, normalization, max pooling and dropout settings come from its implementation, not LeNet.
- **Draft mapping:** Introduction CNN context and Preliminaries convolution; see the actual draft citation map below.

### C15 — `dosovitskiy2021vit` (R23)

**Allowed claim (46 words).** The original Vision Transformer converts an image into flattened fixed-size patches, projects each patch to a token embedding, adds positional information and a classification token, and processes the sequence with a transformer encoder. Its experiments also establish large-scale pretraining and downstream adaptation as central design context.

- **Access:** original official ICLR full-text PDF through indexed extraction; [official PDF](https://openreview.net/pdf/a4aa24aed16fcb6f23d1067f1a5ecf47d7115f63.pdf#page=1), [Google publication record](https://research.google/pubs/an-image-is-worth-16x16-words-transformers-for-image-recognition-at-scale/).
- **Locations:** Section 3.1 and Figure 1; Equations (1)–(4) for token sequence, pre-normalization encoder blocks and final class-token representation; Section 3.2 for transfer.
- **Bibliographic identity:** Dosovitskiy A, Beyer L, Kolesnikov A, Weissenborn D, Zhai X, Unterthiner T, et al. International Conference on Learning Representations. **2021**. No DOI verified.
- **Equation support:** patch count `N = HW/P²`; class-token plus patch sequence with positional embeddings; attention/MLP residual blocks. The project's `224/16 = 14`, hence 196 patches plus one class token, is arithmetic tied to its checkpoint configuration, not a reported experiment.
- **Restriction:** no inference that attention caused the observed score difference, that the current frozen protocol equals their full transfer protocol, or that their training-cost result applies here.
- **Draft mapping:** Introduction and Preliminaries ViT; see the actual draft citation map below.

### C16 — `vaswani2017attention` (R25)

**Allowed claim (43 words).** Vaswani and colleagues define scaled dot-product attention using query–key similarities divided by the square root of the key dimension, followed by softmax weighting of values. Multihead attention combines projected attention outputs. These definitions provide the theoretical notation used to describe the ViT encoder.

- **Access:** original official NeurIPS proceedings full-text PDF; [proceedings PDF](https://proceedings.neurips.cc/paper/2017/file/3f5ee243547dee91fbd053c1c4a845aa-Paper.pdf).
- **Locations:** Section 3.2.1, Equation (1), and Section 3.2.2, Equation (2), pp.3–5.
- **Bibliographic identity:** Vaswani A, Shazeer N, Parmar N, Uszkoreit J, Jones L, Gomez AN, et al. Advances in Neural Information Processing Systems. 2017;30. No DOI verified.
- **Equation support:** `Attention(Q,K,V) = softmax(QKᵀ / sqrt(d_k)) V`. This is a standard definition; no new theorem or task-specific mechanism is claimed.
- **Restriction:** the original task is sequence translation. Do not describe its encoder–decoder network as the exact vision checkpoint, or import its performance findings.
- **Draft mapping:** Preliminaries attention equation; see the actual draft citation map below.

### C17 — `ioffe2015batchnorm` (R26)

**Allowed claim (43 words).** Ioffe and Szegedy introduce batch normalization using minibatch estimates of activation mean and variance, with a learned scale and shift. Their formulation distinguishes training-time minibatch normalization from inference with population estimates. This supplies the normalization concept used in the custom CNN's convolution blocks.

- **Access:** original official PMLR full-text PDF; [PMLR PDF](https://proceedings.mlr.press/v37/ioffe15.pdf), [metadata page](https://proceedings.mlr.press/v37/ioffe15.html).
- **Locations:** Section 3 Normalization via Mini-Batch Statistics, Algorithm 1; Section 3.1 Training and Inference with Batch-Normalized Networks; Section 3.2 convolutional application.
- **Bibliographic identity:** Ioffe S, Szegedy C. Proceedings of the 32nd International Conference on Machine Learning. PMLR. 2015;37:448–456. No DOI verified.
- **Restriction:** no claim that batch normalization measuredly reduced internal covariate shift or caused a project performance effect. Modern PyTorch implementation details and actual normalization placement are established by project code.
- **Draft mapping:** Preliminaries CNN building blocks; see the actual draft citation map below.

### C18 — `loshchilov2019adamw` (R27)

**Allowed claim (42 words).** Loshchilov and Hutter distinguish decoupled weight decay from adding an L2 penalty to the loss in adaptive optimization. AdamW applies parameter shrinkage separately from the loss-gradient moment updates. The distinction supports describing the optimizer and model-specific weight-decay settings explicitly in this experiment.

- **Access:** original official ICLR full-text PDF through indexed extraction; [official PDF](https://openreview.net/pdf?id=Bkg6RiCqY7#page=1).
- **Locations:** Section 2, Equation (1), Proposition 2 and Algorithm 2; original algorithm presents Adam/L2 and AdamW alternatives with typographic differentiation.
- **Bibliographic identity:** Loshchilov I, Hutter F. International Conference on Learning Representations. **2019**. No DOI verified.
- **Equation support:** cite this for the decoupling concept; use `pytorchAdamW` below for the exact PyTorch parameterization of shrinkage by learning rate times weight decay. Do not mechanically copy the paper's decay/schedule notation into a PyTorch equation without reconciling symbols.
- **Restriction:** no convergence guarantee or claimed causal explanation of model differences; upstream optimizer benchmarks are not current results.
- **Draft mapping:** Preliminaries/Methodology optimizer; see the actual draft citation map below.

### C19 — `kumar2022finetuning` (R21)

**Allowed claim (42 words).** Kumar and colleagues distinguish linear probing, which holds a pretrained feature extractor fixed while learning a linear head, from fine-tuning, which updates both extractor and head. This operational distinction identifies the present ViT experiment as frozen-encoder head training rather than full-model adaptation.

- **Access:** original official ICLR full-text PDF through indexed extraction; [official PDF](https://openreview.net/pdf?id=UYneFzXSJWh#page=2).
- **Locations:** Figure 1 and Section 2 Setup; model factorization and the definitions of the two adaptation methods, manuscript pp.2–3.
- **Bibliographic identity:** Kumar A, Raghunathan A, Jones R, Ma T, Liang P. International Conference on Learning Representations. 2022. No DOI verified.
- **Equation support:** `f_(v,B)(x)=vᵀg_B(x)`; probing fixes `B=B₀`; full fine-tuning updates `v` and `B`. A multiclass affine head is the project-specific extension of this notation.
- **Restriction:** the paper's out-of-distribution theory assumes a particular linear setting and its empirical shifts are not this medical dataset. No claim that freezing is generally better, clinically robust, or responsible for the project score gap.
- **Draft mapping:** Introduction and Preliminaries transfer distinction; see the actual draft citation map below.

## Technical and data references

### T01 — `nickparvarDataset`

**Allowed claim (42 words).** The current official dataset metadata identify four classes and version 2, created on 13 February 2026. Its stated raw total is 7,200 images. These current metadata are consistent with the notebook's raw indexing, while the exact downloaded archive/version checksum was not retained.

- **Access:** official Kaggle API response already preserved in [dataset_metadata_checked.json](../../research/dataset_metadata_checked.json), reused from the audit; [dataset page](https://www.kaggle.com/datasets/masoudnickparvar/brain-tumor-mri-dataset). This turn's attempted web API refetch failed; no claim of a newly downloaded archive is made.
- **Locations:** fields `currentVersionNumber`, `versions`, `description`, creator and license; the current API owner is `masoudnickparvar`. The bibliography uses that official owner URL; `nickparvarDataset` remains a stable citation key, not a URL assertion.
- **Identity:** Nickparvar M. Brain Tumor MRI Dataset. Kaggle; version 2, 2026. No dataset DOI verified. Access date 30 December 2026.
- **Restriction:** not a scholarly article. The page does not supply this experiment's cleaned split or patient IDs. Do not substitute earlier papers' dataset counts, claim exact archive identity, or infer that the Kaggle mixture is identical to one upstream clinical cohort.
- **Draft mapping:** Methodology dataset provenance; see the actual draft citation map below.

### T02 — `vitModelCard`

**Allowed claim (40 words).** The Hugging Face model card describes `google/vit-base-patch16-224-in21k` as a base ViT pretrained on ImageNet-21k with 224-pixel inputs and 16-pixel patches. It describes classification-token features and RGB normalization with channelwise mean and standard deviation of 0.5. Local artifacts establish actual use.

- **Access:** full technical model card; [Hugging Face card](https://huggingface.co/google/vit-base-patch16-224-in21k).
- **Locations:** Model description, Training data and Training procedure/Preprocessing. The card explicitly states it was written by the Hugging Face team, not the original Google release team.
- **Identity:** Hugging Face team. Vision Transformer (base-sized model): google/vit-base-patch16-224-in21k. Undated model card, accessed 30 December 2026. No DOI.
- **Restriction:** current card is supplementary technical provenance, not proof of the exact original revision. The project's loaded configuration and checkpoint establish its head, layers, total/trainable parameters and preprocessing. Card-described pooler does not establish that the project classifier used it.
- **Draft mapping:** Methodology checkpoint provenance; see the actual draft citation map below.

### T03 — `pytorchCrossEntropy`

**Allowed claim (43 words).** PyTorch 2.14 documents weighted cross entropy for integer target labels. With the default mean reduction, weighted negative log-likelihood terms are divided by the sum of the target-class weights in the minibatch, excluding ignored targets. The denominator is not generally the unweighted batch size.

- **Access:** complete official versioned API page; [CrossEntropyLoss, PyTorch 2.14](https://docs.pytorch.org/docs/2.14/generated/torch.nn.CrossEntropyLoss.html).
- **Locations:** class-index target case, unreduced loss and the following mean/sum reduction formula; reduction defaults to `mean`.
- **Identity:** PyTorch Contributors. CrossEntropyLoss: PyTorch 2.14 documentation. Undated versioned documentation, accessed 30 December 2026.
- **Equation support:** with no ignored targets and label smoothing zero, `L_B = -sum_(i in B) w_(y_i) log p_(i,y_i) / sum_(i in B) w_(y_i)`.
- **Restriction:** probability-target labels use a different reduction expression; that branch is not this project's integer-label protocol. Training-only class-weight construction is evidenced by local code, not by this API page.
- **Draft mapping:** Preliminaries weighted-loss equation and Methodology criterion; see the actual draft citation map below.

### T04 — `pytorchAdamW`

**Allowed claim (42 words).** PyTorch 2.14 documents AdamW as applying weight decay independently of accumulation into the gradient moments. Its update first shrinks the parameter by learning rate times decay, then applies the adaptive moment update. The default decay value is distinct from the learning rate.

- **Access:** complete official versioned API page; [AdamW, PyTorch 2.14](https://docs.pytorch.org/docs/2.14/generated/torch.optim.AdamW.html).
- **Locations:** API signature and algorithm block; initial shrinkage step and adaptive update; parameter descriptions for `lr`, `betas`, `eps` and `weight_decay`.
- **Identity:** PyTorch Contributors. AdamW: PyTorch 2.14 documentation. Undated versioned documentation, accessed 30 December 2026.
- **Equation support:** ordinary non-AMSGrad minimization shorthand `theta_t = (1-eta_t lambda)theta_(t-1) - eta_t mhat_t/(sqrt(vhat_t)+epsilon)`, with moments computed from the loss gradient. This is implementation notation, not a newly proposed method.
- **Restriction:** local executed code establishes actual optimizer arguments, including different CNN/ViT decay. Defaults do not establish arguments that were not preserved or executed. No causal or convergence claim follows.
- **Draft mapping:** optional Preliminaries optimizer equation/Methodology; see the actual draft citation map below.

## Actual draft citation map

This map was checked against the three current section files after their initial drafting. `I`, `P` and `M` identifiers are traceability comments, not manuscript citation numbers. Ranges in a Methodology comment cover the associated unnumbered prose paragraphs. Uncited project statements must be checked against the local evidence matrix rather than inferred from a literature source.

| Draft location | Claim IDs and citation keys | Evidence boundary |
|---|---|---|
| [Introduction I01](sections/01_introduction.tex) | C01 `asiri2023vit`; C05 `albalawi2024customcnn` | Research model/task context; current task scope is local |
| Introduction I02 | C08 `tejani2024claim`; C12 `varoquaux2022failures` | Reporting and evaluation rationale |
| Introduction I03 | C14 `lecun1998gradient`; C03 `abdelwahab2023btcfcnn`; C05 `albalawi2024customcnn` | CNN concepts and differing custom designs |
| Introduction I04 | C04 `rasheed2023enhancement`; C06 `rustom2024transfer` | Preprocessing/transfer/label-space diversity; no imported scores |
| Introduction I05 | C15 `dosovitskiy2021vit`; T02 `vitModelCard` | ViT/pretraining context; actual loaded model is local evidence |
| Introduction I06 | C01 `asiri2023vit`; C02 `hossain2024vit`; C07 `jayaraman2025hybrid` | Restricted neighboring approaches; Hossain remains abstract-only |
| Introduction I07 | C19 `kumar2022finetuning` | Frozen probing versus full fine-tuning; no transferred OOD conclusion |
| Introduction I08 | C11 `kapoor2023leakage`; C13 `yagis2021leakage` | Leakage principles; no demonstrated project patient overlap |
| Introduction I09 and following research-question paragraph | C09 `maierhein2024metrics`; C10 `reinke2024pitfalls` | Task-specific evaluation rationale; project metric/result inventory is local |
| Introduction I10 | No scholarly citation required | Local notebook, result CSVs, checkpoints and evidence matrix; one run only |
| Introduction I11 | No scholarly citation required | Bounded descriptions of supplied experiment/prototype artifacts |
| Introduction I12 | No scholarly citation required | Manuscript roadmap and missing-evidence inventory |
| [Preliminaries P01–P02](sections/02_preliminaries.tex) | No external empirical claim | Local labels/input geometry; standard notation/softmax definition; no calibration claim |
| Preliminaries P03 | C14 `lecun1998gradient`; C17 `ioffe2015batchnorm` | Convolution and normalization concepts; exact architecture from local code |
| Preliminaries P04 | C15 `dosovitskiy2021vit`; C16 `vaswani2017attention` | Token and attention definitions; actual sizes and classifier from checkpoint/config |
| Preliminaries P05 | T03 `pytorchCrossEntropy` | Integer-label weighted-mean reduction; weight construction from local notebook |
| Preliminaries P06 | C19 `kumar2022finetuning` | Encoder constraint; executed freeze setting from local notebook |
| Preliminaries P07 | C09 `maierhein2024metrics`; C10 `reinke2024pitfalls` | Metric-choice limitations; standard definitions and zero-division handling from implementation |
| [Methodology M01–M03](sections/03_methodology.tex) | T01 `nickparvarDataset` | Only source metadata from Kaggle; cleaning/split counts and limitations from local artifacts |
| Methodology M04 | T02 `vitModelCard` | External normalization/checkpoint provenance; actual transform/DataLoader pipeline from local code |
| Methodology M05 | No new scholarly citation required | Exact custom architecture and parameter count from notebook/checkpoint |
| Methodology M06 | C15 `dosovitskiy2021vit`; T02 `vitModelCard` | Model provenance; total/trainable counts, config and frozen setting from local artifacts |
| Methodology M07–M10 | C18 `loshchilov2019adamw`; T04 `pytorchAdamW` | Optimizer concept/update; hyperparameters, stopping, seeds and environment from local artifacts |
| Methodology M11–M12 | No new scholarly citation required | Saved evaluation, histories, CSV exports and existing app-verification report |
| Methodology M13 | C16 `vaswani2017attention` | Standard symbolic dense-operation orders; no measured FLOPs or efficiency conclusion |

Project support for this table is indexed in [ARTICLE_EVIDENCE_MATRIX.md](../../docs/ARTICLE_EVIDENCE_MATRIX.md), including notebook cell locations and hashes. This citation ledger does not independently rerun or alter the experiments.

## Exclusions and handoff checks

- R07 grade-classification paper, R30 ResNet, and other unused audit candidates are not included merely to increase reference count. R12 was not needed once seven MRI-study candidates were available.
- Hossain remains abstract-only; all other scholarly entries have relevant original full-text sections accessible as documented. Model/data/API sources are technical references, not peer-reviewed studies.
- First-six-author-plus-`others` BibTeX lists intentionally support Vancouver truncation. Accents that were damaged in the saved metadata were checked against the original article author text and represented with TeX escapes (for example García, Gaël, Heckmann-Nötzel, Léon).
- The only locally downloaded article copy is LeCun's 889,093-byte author manuscript, needed for visual inspection after garbled text extraction; source URL is recorded above. A page-6 image is an inspection aid, not a manuscript figure. No notebook output or checkpoint was edited.
- No literature scores are authorized for a numerical leaderboard; no literature source establishes this project's missing clinical, patient-level, uncertainty, calibration or statistical evidence.
- All 23 bibliography keys are cited in the current three-section draft and mapped above. Numerical Vancouver labels remain assigned by BibTeX at build time, rather than fixed in this ledger.

## Vancouver DOI display compatibility

The unchanged CTAN `vancouver.bst` recognizes the DOI field but sets `adddoiresolver` to zero by default. Each verified journal DOI is therefore retained in its metadata field and repeated as a bibliographic `note` so the standard style can print it. Redundant journal DOI-resolver URLs were removed from the bibliography entries; original source URLs remain in this ledger. The journal class and downloaded style are not modified. Final typesetting is still unverified because no TeX engine is available.
