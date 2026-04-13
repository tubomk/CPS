from __future__ import annotations


def _build_cross_platform_font_rcparams() -> dict:
    import matplotlib.font_manager as font_manager

    preferred_serif_fonts = [
        "Times New Roman",
        "Liberation Serif",
        "Nimbus Roman",
        "Nimbus Roman No9 L",
        "STIX Two Text",
        "STIXGeneral",
        "DejaVu Serif",
    ]

    available_fonts = {font.name for font in font_manager.fontManager.ttflist}
    serif_fallbacks = [
        font_name for font_name in preferred_serif_fonts if font_name in available_fonts
    ]

    if not serif_fallbacks:
        serif_fallbacks = ["DejaVu Serif"]

    font_rcparams = {
        "font.family": "serif",
        "font.serif": serif_fallbacks,
    }

    if "Times New Roman" in serif_fallbacks:
        font_rcparams.update(
            {
                "mathtext.fontset": "custom",
                "mathtext.rm": "Times New Roman",
                "mathtext.it": "Times New Roman:italic",
                "mathtext.bf": "Times New Roman:bold",
            }
        )
    else:
        font_rcparams.update({"mathtext.fontset": "stix"})

    return font_rcparams


def _in_ipython() -> bool:
    try:
        get_ipython()  # type: ignore[name-defined]
        return True
    except NameError:
        return False


def _inject_ipython_widget_css(light_mode: bool = False) -> None:
    try:
        from IPython.display import HTML, display
    except ImportError:
        return

    if light_mode:
        css = """
        <style>
        .cell-output-ipywidget-background { background-color: transparent !important; }
        :root {
            --jp-widgets-color: var(--vscode-editor-foreground, black);
            --jp-widgets-font-size: var(--vscode-editor-font-size, 13px);
        }
        </style>
        """
    else:
        css = """
        <style>
        .cell-output-ipywidget-background { background-color: transparent !important; }
        :root {
            --jp-widgets-color: var(--vscode-editor-foreground);
            --jp-widgets-font-size: var(--vscode-editor-font-size);
        }
        </style>
        """

    display(HTML(css))


def _font_scaling_rcparams(
    figsize: tuple[float, float] = (9,6),
    base_fontsize: float = 12.0,
    reference_figsize: tuple[float, float] = (4, 3),
) -> dict:
    """
    Skaliert Schriftgrößen anhand der Figure-Größe.

    figsize:
        Zielgröße der Figure in inches.
    base_fontsize:
        Basis-Schriftgröße für die Referenzgröße.
    reference_figsize:
        Figure-Größe, für die base_fontsize gelten soll.
    """
    width, height = figsize
    ref_width, ref_height = reference_figsize

    scale = ((width / ref_width) + (height / ref_height)) / 2.0

    label_size = base_fontsize * scale
    tick_size = label_size * 0.9
    title_size = label_size * 1.15
    legend_size = label_size * 0.7

    return {
        "font.size": label_size,
        "axes.titlesize": title_size,
        "axes.labelsize": label_size,
        "xtick.labelsize": tick_size,
        "ytick.labelsize": tick_size,
        "legend.fontsize": legend_size,
    }


def dark_style(
    figsize: tuple[float, float] = (9, 6),
    base_fontsize: float = 12.0,
) -> None:
    import matplotlib.pyplot as plt

    rcparams = {
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
        "savefig.transparent": False,
        "axes.facecolor": (1, 1, 1, 0.15),
        "axes.labelcolor": "white",
        "xtick.color": "white",
        "ytick.color": "white",
        "xtick.direction": "in",
        "ytick.direction": "in",
        "text.color": "white",
        "grid.color": "white",
        "grid.alpha": 0.3,
        "axes.grid": True,
        "grid.linewidth": 0.5,
        "axes.edgecolor": "white",
        "legend.framealpha": 0.05,
        "legend.edgecolor": "white",
    }

    rcparams.update(_build_cross_platform_font_rcparams())
    rcparams.update(_font_scaling_rcparams(figsize=figsize, base_fontsize=base_fontsize))

    if _in_ipython():
        rcparams["figure.facecolor"] = "none"
        plt.rcParams.update(rcparams)
        _inject_ipython_widget_css(light_mode=False)
    else:
        rcparams["figure.facecolor"] = "#0d1117"
        plt.rcParams.update(rcparams)


def light_style(
    grid_color: str = "black",
    figsize: tuple[float, float] = (9, 6),
    base_fontsize: float = 12.0,
) -> None:
    import matplotlib.pyplot as plt

    rcparams = {
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
        "savefig.transparent": False,
        "axes.facecolor": "none",
        "axes.labelcolor": "black",
        "xtick.color": "black",
        "ytick.color": "black",
        "xtick.direction": "in",
        "ytick.direction": "in",
        "text.color": "black",
        "grid.color": grid_color,
        "grid.alpha": 0.18,
        "axes.grid": True,
        "grid.linewidth": 0.5,
        "axes.edgecolor": "black",
        "legend.framealpha": 0.12,
        "legend.edgecolor": "black",
        "legend.facecolor": "none",
    }

    rcparams.update(_build_cross_platform_font_rcparams())
    rcparams.update(_font_scaling_rcparams(figsize=figsize, base_fontsize=base_fontsize))

    if _in_ipython():
        rcparams["figure.facecolor"] = "none"
        plt.rcParams.update(rcparams)
        _inject_ipython_widget_css(light_mode=True)
    else:
        rcparams["figure.facecolor"] = "white"
        plt.rcParams.update(rcparams)