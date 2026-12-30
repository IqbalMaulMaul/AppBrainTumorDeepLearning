# Partial JICHI manuscript source

Entry point: `main.tex`. Editable text is in `sections/01_introduction.tex`, `02_preliminaries.tex`, and `03_methodology.tex`. This is a three-section working draft, not a completed manuscript or a submission PDF.

`jichi.cls` is an unchanged copy of the official source downloaded through the journal's Overleaf link. Provenance and the pristine source are in `../../research/journal_template/`. The template README declares CC BY-SA 4.0; attribution is retained here. The journal's live typography instructions conflict with its class; this draft retains the supplied class rather than resolving that editorial issue silently.

The working title is set in a plain draft front-matter block. The class's sample DOI/history/issue defaults and example authors are not displayed. No author, funding, ethics or conflict declaration has been fabricated. Abstract, Results and Discussion, Conclusion and Future Works, and declarations remain outside this task.

The diagram is editable as both `Figures/experimental_workflow.tex` (TikZ, included by Methods) and `Figures/experimental_workflow.svg` (standalone vector review copy). It represents the existing protocol, not a new experiment.

`references.bib` contains only the 23 sources cited in these sections. Their claim limits, access levels and paragraph mappings are recorded in `CITATION_TRACEABILITY.md`. Numeric citations use the class's `natbib` configuration and Vancouver bibliography style. The unchanged `vancouver.bst` is bundled from the [CTAN Vancouver package](https://ctan.org/pkg/vancouver), maintained by Folkert van der Beek under LPPL 1.3. It recognizes DOI metadata but disables DOI resolver output by default; verified journal DOIs are mirrored in bibliographic notes so they are not lost. Do not remove those notes without checking the chosen style's output.

No TeX engine is available in the checked local environment. On a computer with TeX Live or MiKTeX and the required packages, compile a **draft** from this folder:

```text
pdflatex -interaction=nonstopmode -halt-on-error main.tex
bibtex main
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

Required packages are those loaded by the official class, plus `tikz` and `tabularx`. The class already imports `algorithm2e`; the draft does not import it a second time. Compilation warnings are not suppressed. Any resulting `main.pdf` remains a working draft with unresolved journal-format and evidence limitations.

See `DRAFT_STATUS.md` for measured word counts, checks, unresolved requirements and the exact compilation status.
