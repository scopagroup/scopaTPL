filename=talk

#  LuaLaTeX is required: the template uses fontspec/unicode-math with
#  Fira Sans, Fira Math and STIX Two Math.  It does NOT build with pdflatex.
compile=latexmk -f -lualatex

all:
	${compile} -halt-on-error ${filename}.tex
	open -a Skim ${filename}.pdf

clean:
	rm -f *.aux *.log *.dvi *.blg *.bbl 	\
          *.fls *.fdb_latexmk *.out    		\
          *.brf *.snm *.toc *.nav *.synctex.gz 	\
          *.pdfsync *.bcf *.run.xml *.pdf
	@echo Cleaned ....!
