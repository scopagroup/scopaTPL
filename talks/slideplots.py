"""Matplotlib setup for figures that match template.tex.

    import sys; sys.path.insert(0, "<this folder>")
    from slideplots import use_slide_style, slide_figsize
    use_slide_style()
    fig, ax = plt.subplots(figsize=slide_figsize(14.5, 6.0))  # cm on the slide
    ...
    fig.savefig("myplot.pdf")          # include unscaled: \\includegraphics{myplot}

A .mplstyle file cannot register fonts, so this module first adds the Fira
Sans OpenType files that ship with TeX Live (the same font the slides use),
then applies slides.mplstyle.
"""
import glob
import os
import subprocess
import warnings

import matplotlib.pyplot as plt
from matplotlib import font_manager

HERE = os.path.dirname(os.path.abspath(__file__))
STYLE = os.path.join(HERE, "slides.mplstyle")

TEXTWIDTH_CM = 14.5   # slide text width: 16cm paper minus two 0.75cm rails


def _fira_dir():
    """Directory holding FiraSans-*.otf: ask kpsewhich, then try known spots."""
    try:
        out = subprocess.run(["kpsewhich", "FiraSans-Regular.otf"],
                             capture_output=True, text=True, timeout=10)
        path = out.stdout.strip()
        if path:
            return os.path.dirname(path)
    except (OSError, subprocess.SubprocessError):
        pass
    for pattern in ("/usr/local/texlive/*/texmf-dist/fonts/opentype/public/fira",
                    os.path.expanduser("~/Library/Fonts"), "/Library/Fonts"):
        for d in sorted(glob.glob(pattern), reverse=True):
            if glob.glob(os.path.join(d, "FiraSans-*.otf")):
                return d
    return None


def use_slide_style():
    """Register Fira Sans and apply slides.mplstyle."""
    d = _fira_dir()
    if d:
        for f in glob.glob(os.path.join(d, "FiraSans-*.otf")):
            font_manager.fontManager.addfont(f)
    else:
        warnings.warn("Fira Sans not found; figures will not match the slide font.")
    plt.style.use(STYLE)


def slide_figsize(width_cm=TEXTWIDTH_CM, height_cm=6.0):
    """Figure size in inches for a figure that will appear width x height cm."""
    return (width_cm / 2.54, height_cm / 2.54)
