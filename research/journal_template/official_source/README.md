# JICHI Official LaTeX Template
**Journal of Intelligent Computing and Health Informatics** *Universitas Muhammadiyah Semarang (UNIMUS)*

## Overview
This is the official LaTeX submission template for the **Journal of Intelligent Computing and Health Informatics (JICHI)**. This template is designed to meet the rigorous standards of high-impact (Q1) publication layouts, utilizing a clean, double-column (sidebar style) format inspired by Taylor & Francis styles.

It comes pre-configured with:
* **Typography:** Professional pairing of *Libertinus* (Serif) for body text and *Helvetica* (Sans-Serif) for headings.
* **Math Support:** Full AMS math environments (`amsmath`, `amssymb`, `amsfonts`).
* **Algorithms:** Pre-configured `algorithm2e` environment for standardized pseudocode.
* **Citation Style:** Vancouver (Numeric) style with automatic sorting and compression.

## File Structure
* `template.tex` : The main manuscript file. **Start writing here.**
* `jichi.cls`    : The document class file defining the layout and style. Do not edit this unless necessary.
* `references.bib`: The BibTeX database for your citations.
* `Figures/`     : Directory to store your high-resolution images.
* `README.md`    : This documentation file.

## Quick Start Guide

1.  **Main Document:** Ensure `template.tex` is set as the *Main Document* in your editor settings.
2.  **Compilation:** Use **pdfLaTeX** as the compiler (required for `microtype` and font packages).
3.  **Metadata:** Update the following fields in the preamble of `template.tex`:
    ```latex
    \articletype{Research Article} % or Review Article
    \title{Your Title Here}
    \author{Author Name \orcid{...}}
    \affiliation{Department, University, Country}
    \corres{Name \href{mailto:email@domain.com}{email@domain.com}}
    ```
4.  **Citations:** Add your references to `references.bib` and cite them in the text using `\cite{key}`.
    * *Example:* `\cite{Liu2026}` becomes `[1]`.
    * *Multiple:* `\cite{Liu2026, Zhang2026}` becomes `[1, 2]`.

## Key Dependencies
This class relies on standard TeX Live packages. If compiling locally, ensure you have:
* `algorithm2e`
* `libertinus`
* `microtype`
* `natbib` / `cite`
* `geometry`

## License
This template is licensed under the **Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)**.
Copyright © 2026 JICHI, Universitas Muhammadiyah Semarang.

**Official Website:** [https://jurnal.unimus.ac.id/index.php/ICHI](https://jurnal.unimus.ac.id/index.php/ICHI)