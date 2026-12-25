# UYMS 2027 paper (CEUR-ART, one column). `make tables` rebuilds the tables from fault-injection/out.
LATEX = pdflatex -interaction=nonstopmode
paper.pdf: paper.tex references.bib $(wildcard fault-injection/out/*.tex)
	$(LATEX) paper >/dev/null || true
	bibtex paper
	$(LATEX) paper >/dev/null || true
	$(LATEX) paper >/dev/null || true
	$(LATEX) -halt-on-error paper >/dev/null
	@grep -E "^!|undefined|multiply|Overfull" paper.log || true

tables:
	cd fault-injection && python3 analyze.py

test:
	cd fault-injection && python3 -m pytest -q tests

.PHONY: tables test
