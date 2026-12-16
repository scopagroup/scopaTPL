# SCOPA talk template

Standalone: `template.tex`, `macros.tex`, `refs.bib` and `logos/` are the
whole thing. Copy the folder, edit `talk.tex`, run `make`.

## Requirements

This template does **not** build with pdflatex.

| | |
|---|---|
| engine | LuaLaTeX (the makefile calls it) |
| bibliography | biber |
| fonts | Fira Sans (headings, title page), TeX Gyre Pagella X (body text), TeX Gyre Pagella Math, STIX Two Math |

All of them ship with TeX Live (`fira`, `newpx`, `tex-gyre-math`,
`stix2-otf`). A missing font stops the build with "cannot find font" rather
than silently substituting.

## A talk sets four things

The affiliation (Department of Mathematics, Tufts University) lives in
`template.tex`, because it is the same on every SCOPA talk. A talk normally
declares only:

```latex
\presenter{First}{Last}
\title[]{Title of Talk}
\venue{Conference or Seminar, 2027}
\funding{NSF DMS 0000000}
```

`\author`, `\institute` and `\date` still work and still win if you set them.
`\venue` and `\date` share the last line of the title page
("venue · date"); both are optional.

## Title page

From the top: the title in a flat tinted panel, then the credit block on the
left and the Tufts logo on the right.

- **Name.** `\presenter{First}{Last}` sets it: first name in Tufts blue,
  surname in Fira Sans SemiBold, dark navy, at 20pt, the strongest line of
  the block. A talk that sets its own `\author` (a joint talk) gets that
  line as typed, in black. The PDF metadata always has the plain name.
- **SCOPA wordmark** under the name (`logos/scopa-wordmark.pdf`, the O is the
  160-seed spiral), 0.80cm tall. `\setlength{\groupwordmarkheight}{...}`
  resizes it; `\renewcommand{\groupwordmark}{}` drops it.
- **Affiliation, funding, venue · date**, one line each; empty ones vanish.
- **No teaser images.** The title-page image strip is retired; the panel is
  centred in the space above the credit block.

| knob | default | to change it |
|---|---|---|
| `\presenter{First}{Last}` | `First` `Last` | set it in every talk |
| `namefirstcolor`, `namelastcolor` | `tuftsblue`, `s1color` | `\colorlet{namelastcolor}{p1dark}` |
| `\groupwordmarkheight` | 0.80cm | `\setlength{\groupwordmarkheight}{0.6cm}` |
| `\groupwordmark` | the wordmark | `\renewcommand{\groupwordmark}{}` |
| `\grouplogo` | empty | `\renewcommand{\grouplogo}{\includegraphics[height=1.5cm]{scopa-mark}}` puts the seed mark left of Tufts, with a hairline |
| `\institutionlogo` | `\grouplogo` + Tufts logo | `\renewcommand` to replace the whole column |

## Things that will bite you

- **Frame bodies are top-aligned** (the `[t]` class option, set in the
  template). Section dividers and the closing slide need `[c]` on the frame:
  `\begin{frame}[plain,c]`. A `\vfill` will *not* centre them — it loses to
  beamer's own bottom fill.
- **`\contentend`** goes after your last real slide, before references and
  backup. It is what stops the progress bar counting backmatter. Needs two
  runs, like any `\label`.
- **`\fncite{\cite{...}}`** renders in the footer, not where you write it.
  Don't use it on a `[plain]` frame — plain frames have no footer, so the
  citation silently carries to the next slide.
- **`\showreferences`**, not a bare `\printbibliography`. At body size
  biblatex fits *one* reference per slide.
- **Big fonts mean little fits.** Body text is 20.7pt and frame titles are
  27pt, deliberately. If a slide overfulls, cut words rather than shrinking
  type — every frame in `talk.tex` was trimmed to fit rather than scaled.

## Figures

Make plots at the size they appear on the slide and include them unscaled;
`slideplots.py` + `slides.mplstyle` set matplotlib up for that (Fira Sans,
the template's colours, 13/15pt ticks and labels):

```python
import sys; sys.path.insert(0, "<this folder>")
from slideplots import use_slide_style, slide_figsize
use_slide_style()
fig, ax = plt.subplots(figsize=slide_figsize(14.5, 6.0))   # cm on the slide
```

## Switches

```latex
\finaltrue        % \finalfalse stamps DRAFT in the footer
\showfigstrue     % \showfigsfalse for fast text-only builds
\showanimtrue     % \showanimfalse skips \animategraphics
\appendixtrue     % backup slides don't inflate the frame count
\progressbartrue  % hairline progress bar at the bottom edge
\footruletrue     % thin rule above the footer (off by default)
\sectioncuetrue   % section name next to the page number (off by default)
```
