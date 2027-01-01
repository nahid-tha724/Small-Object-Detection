import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from IPython.display import display

fig, (ax_main, ax_side) = plt.subplots(1, 2, figsize=(13, 5.5), gridspec_kw={"width_ratios": [3.2, 1.3]})
ax_main.set_xlim(0, 100)
ax_main.set_ylim(0, 60)
ax_main.axis("off")

stages = [
    ("Input\nImage", 4, 24, "#ECEFF1"),
    ("Backbone\nStages", 22, 24, "#CFD8DC"),
    ("FPN / Neck", 44, 24, "#BBDEFB"),
    ("Detection\nHeads", 72, 24, "#C8E6C9"),
]
for label, x, y, col in stages:
    box = FancyBboxPatch((x, y), 16, 14, boxstyle="round,pad=0.6", facecolor=col, edgecolor="#333333", linewidth=1.2)
    ax_main.add_patch(box)
    ax_main.text(x + 8, y + 7, label, ha="center", va="center", fontsize=9.5, fontweight="bold")

for x0, x1 in [(20.5, 21.8), (38.5, 43.8), (60.5, 71.8)]:
    ax_main.add_patch(FancyArrowPatch((x0, 31), (x1, 31), arrowstyle="->", mutation_scale=13, color="#333333"))

interventions = [
    ("1. Shallow Detail\n(P2 / Stride-4)", 30, 48, "#FFE0B2"),
    ("2. Cross-Scale\nAlignment", 52, 48, "#F8BBD0"),
    ("3. Attention / Wavelet\nFiltering", 52, 8, "#D1C4E9"),
]
for label, x, y, col in interventions:
    box = FancyBboxPatch((x, y), 24, 9.5, boxstyle="round,pad=0.5", facecolor=col, edgecolor="#444444", linewidth=1.1)
    ax_main.add_patch(box)
    ax_main.text(x + 12, y + 4.75, label, ha="center", va="center", fontsize=8.5, fontweight="bold")

ax_main.add_patch(FancyArrowPatch((30, 38.5), (38, 47.5), arrowstyle="->", mutation_scale=11, color="#BF360C"))
ax_main.add_patch(FancyArrowPatch((52, 38.5), (56, 47.5), arrowstyle="->", mutation_scale=11, color="#880E4F"))
ax_main.add_patch(FancyArrowPatch((52, 23.5), (56, 18.0), arrowstyle="->", mutation_scale=11, color="#4A148C"))

ax_side.axis("off")
cost_text = (
    "Typical Cost Profile\n\n"
    "1. Shallow P2 Head\n"
    "  Higher memory traffic;\n"
    "  higher GFLOPs (e.g. 39.5)\n\n"
    "2. Cross-Scale Fusion\n"
    "  Extra params & gather\n"
    "  latency overhead\n\n"
    "3. Attention / Wavelet\n"
    "  Runtime-dependent\n"
    "  transform/op latency"
)
ax_side.text(0.05, 0.92, cost_text, va="top", ha="left", fontsize=9.2, bbox=dict(boxstyle="round,pad=0.6", facecolor="#FAFAFA", edgecolor="#777777"))

plt.suptitle("Figure 5. Intervention Points for Feature Enhancement in Small-Object Detectors", fontsize=12.5, fontweight="bold")
plt.tight_layout(rect=[0, 0, 1, 0.94])
fig.savefig("/content/figure_5_feature_enhancement.png", dpi=300, bbox_inches="tight")
display(fig)
plt.close(fig)
