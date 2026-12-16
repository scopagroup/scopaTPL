#  LuaLaTeX is required: the fonts (Fira Sans, Palatino, Pagella Math) are
#  loaded with fontspec/unicode-math, as in the talk template.
compile=latexmk -lualatex

# ---------------------------------------------------------------------------
#   make          build the poster and open it   [default]
#   make poster   build the poster, no viewer
#   make view     open the poster
#   make clean    remove auxiliary files and the PDF
# ---------------------------------------------------------------------------

.PHONY: all poster view clean

all: poster view
	@echo Done ....!

poster:
	${compile} -halt-on-error poster.tex

view:
	open -a Skim poster.pdf

clean:
	rm -f *.aux *.log *.dvi *.blg *.bbl \
	      *.fls *.fdb_latexmk *.out     \
	      *.brf *.snm *.toc *.nav       \
	      *.pdfsync *.synctex.gz *.spl *.pdf \
	      logos/*-eps-converted-to.pdf
	@echo Cleaned ....!
