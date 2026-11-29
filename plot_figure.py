"""Redraw Figure 2 of the NNBC report from the saved participant scores."""

from pathlib import Path

import matplotlib
import numpy as np
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D


ROOT = Path(__file__).resolve().parent
ORANGE = "#C44E12"
GREY = "#7B8790"
BLUE = "#246D83"
DARK = "#333333"


def draw_figure(scores):
    ndm = scores[scores.condition.str.startswith("NDM_")]
    random = scores[scores.condition.str.startswith("RANDOM_")]
    full_median = scores.loc[scores.condition == "Full", "score"].median()

    plt.rcdefaults()
    plt.rcParams.update({
        "font.family": "DejaVu Sans", "font.size": 8, "axes.labelsize": 8,
        "xtick.labelsize": 7, "ytick.labelsize": 7,
    })
    fig, (overall, paired) = plt.subplots(2, 1, figsize=(5.5, 3.65), sharex=True)
    fig.subplots_adjust(left=.14, right=.985, bottom=.15, top=.85, hspace=.95)

    labels = []
    paired_differences = []
    ndm_medians = []
    for i, (condition, group) in enumerate(ndm.groupby("condition", sort=True)):
        dimension = group.dimension.iloc[0]
        controls = random[random.dimension == dimension].pivot(
            index="participant", columns="condition", values="score"
        ).sort_index(axis="columns")
        ndm_scores = group.set_index("participant").score.sort_index()
        labels.append(f"{condition.removeprefix('NDM_')}\n{dimension}D")

        # Panel A: one median across readers for each random draw.
        control_medians = controls.median(axis=0)
        overall.scatter(i - .12 + np.linspace(-.13, .13, len(control_medians)),
                        control_medians, s=9, color=GREY, alpha=.7, linewidths=0, zorder=3)
        ndm_medians.append(ndm_scores.median())

        # Panel B: average the controls within each reader before subtraction.
        differences = ndm_scores - controls.mean(axis=1)
        paired_differences.extend(differences)
        paired.scatter(i + np.linspace(-.22, .22, len(differences)), differences,
                       color=BLUE, s=13, edgecolor="white", linewidth=.25, alpha=.85, zorder=4)
        paired.plot([i - .27, i + .27], [differences.median()] * 2,
                    color=ORANGE, linewidth=2, zorder=5)

    positions = np.arange(len(labels))
    overall.scatter(positions + .16, ndm_medians, marker="D", s=25,
                    color=ORANGE, edgecolor="white", linewidth=.35, zorder=5)
    overall.axhline(full_median, color=DARK, linestyle="--", linewidth=.9)
    overall.set_ylim(0, .14)
    overall.set_yticks([0, .04, .08, .12])
    overall.set_ylabel("Median participant score")
    overall.set_title("A  Overall encoding scores", loc="left", fontweight="bold", fontsize=9, pad=22)

    paired.axhline(0, color=DARK, linestyle="--", linewidth=.9)
    paired.set_ylim(min(paired_differences) - .012, max(paired_differences) + .012)
    paired.set_ylabel("Paired score difference")
    paired.set_title("B  Within-participant differences: NDM - Random",
                     loc="left", fontweight="bold", fontsize=9, pad=22)
    paired.set_xticks(positions, labels)
    paired.set_xlabel("NDM subspace and dimensionality", labelpad=6)

    for ax in (overall, paired):
        ax.spines[["top", "right"]].set_visible(False)
        ax.spines[["left", "bottom"]].set_color("#B0B7BE")
        ax.grid(axis="y", color="#E4E8EA", linewidth=.5)
        ax.set_axisbelow(True)
        ax.set_xlim(-.55, len(labels) - .45)
        ax.tick_params(length=2)
    for i, tick in enumerate(paired.get_xticklabels()):
        if tick.get_text().startswith(("S04\n", "S07\n")):
            tick.set_fontweight("bold")
            for ax in (overall, paired):
                ax.axvspan(i - .45, i + .45, color="#F5F7F8", zorder=0)

    legend_style = dict(loc="lower left", bbox_to_anchor=(-.02, 1.015),
                        frameon=False, fontsize=7, borderaxespad=0,
                        columnspacing=1.7, handlelength=1.7)
    overall.legend(handles=[
        Line2D([], [], marker="D", linestyle="none", color=ORANGE, markersize=4, label="NDM"),
        Line2D([], [], marker="o", linestyle="none", color=GREY, markersize=3, label="Random subspace"),
        Line2D([], [], linestyle="--", color=DARK, linewidth=.9, label="Full (768D)"),
    ], ncol=3, **legend_style)
    paired.legend(handles=[
        Line2D([], [], marker="o", linestyle="none", color=BLUE, markersize=3.5, label="Participant"),
        Line2D([], [], color=ORANGE, linewidth=2, label="Median difference"),
    ], ncol=2, **legend_style)
    return fig


if __name__ == "__main__":
    scores = pd.read_csv(ROOT / "data/figure-2-scores.csv", dtype={"participant": str})
    figure = draw_figure(scores)
    output = ROOT / "figures/figure-2.png"
    output.parent.mkdir(exist_ok=True)
    figure.savefig(output, dpi=240, facecolor="white")
    plt.close(figure)
    print(f"Saved {output}")
