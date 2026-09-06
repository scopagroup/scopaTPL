# SCOPA talk template

Standalone: `template.tex`, `macros.tex`, `refs.bib` and `logos/` are the
whole thing. Copy the folder, edit `talk.tex`, run `make`.

## Requirements

This template does **not** build with pdflatex.

| | |
|---|---|
| engine | LuaLaTeX (the makefile calls it) |
| bibliography | biber |
| fonts | Fira Sans, Fira Math, STIX Two Math |

All three fonts ship with TeX Live (`fira`, `firamath`, `stix2-otf`). A
missing font stops the build with "cannot find font" rather than silently
substituting.

## A talk sets three things

The author and affiliation live in `template.tex`, because they are the same
on every SCOPA talk. A talk normally declares only:

```latex
\title[]{Title of Talk}
\venue{Conference or Seminar, 2027}
\funding{NSF DMS 0000000}
```

`\author`, `\institute` and `\date` still work and still win if you set them.
`\venue` falls back to `\insertdate`, so `\date{<conference>}` also works.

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
