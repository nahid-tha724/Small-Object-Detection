import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from IPython.display import display

fig, ax = plt.subplots(figsize=(14, 8))
ax.set_xlim(0, 100)
ax.set_ylim(0, 60)
ax.axis("off")

layers = [
    ("Representation Preservation", 48, "#DCEAF7", [
        "P2 / Shallow Heads\n[12], [48], [50], [7]",
        "Wavelet & Frequency\n[10], [104], [75], [97]",
        "Cross-Modal Fusion\n[119], [30], [28], [25]",
    ]),
    ("Contextual Modelling", 35, "#E2EFDA", [
        "Multi-Scale Fusion\n[52], [131], [82]",
        "Attention & Context\n[11], [117], [77]",
        "State-Space (Mamba)\n[19], [93], [28], [9]",
    ]),
    ("Computation & Supervision", 22, "#FFF2CC", [
        "Region-Adaptive\n[114], [90], [128]",
        "Lightweight Blocks\n[80], [7], [49], [96]",
        "Scale-Aware Losses\n[10], [5], [61]",
    ]),
    ("Compression & Deployment", 9, "#FCE4D6", [
        "Pruning & Quantization\n[122], [39], [71]",
        "Distillation\n[122], [114], [44]",
        "Runtime Co-Design\n[39], [68], [50]",
    ]),
]

for title, y, color, boxes in layers:
    header = FancyBboxPatch((2, y), 24, 9.5, boxstyle="round,pad=0.6", facecolor=color, edgecolor="#333333", linewidth=1.2)
    ax.add_patch(header)
    ax.text(14, y + 4.75, title, ha="center", va="center", fontsize=10, fontweight="bold", color="#111111")
    for idx, label in enumerate(boxes):
        x = 30 + idx * 23.5
        box = FancyBboxPatch((x, y), 21, 9.5, boxstyle="round,pad=0.6", facecolor="#FFFFFF", edgecolor="#555555", linewidth=1.0)
        ax.add_patch(box)
        ax.text(x + 10.5, y + 4.75, label, ha="center", va="center", fontsize=8.8, color="#222222")

pipeline_y = 1.5
stages = ["Input Frame", "Backbone", "Neck / Fusion", "Head", "Edge Runtime"]
for i, s in enumerate(stages):
    x = 6 + i * 19
    rect = FancyBboxPatch((x, pipeline_y), 14, 4.2, boxstyle="round,pad=0.3", facecolor="#F2F2F2", edgecolor="#444444", linewidth=1.0)
    ax.add_patch(rect)
    ax.text(x + 7, pipeline_y + 2.1, s, ha="center", va="center", fontsize=8.8, fontweight="bold")
    if i < len(stages) - 1:
        arr = FancyArrowPatch((x + 14.3, pipeline_y + 2.1), (x + 18.7, pipeline_y + 2.1), arrowstyle="->", mutation_scale=12, color="#444444")
        ax.add_patch(arr)

for y_src, y_dst in [(48, 36.2), (35, 23.2), (22, 10.2)]:
    arr = FancyArrowPatch((14, y_src - 0.5), (14, y_dst + 9.8), arrowstyle="<->", mutation_scale=12, color="#666666", linestyle="--")
    ax.add_patch(arr)

plt.suptitle("Figure 2. Conceptual Taxonomy of Efficient Small-Object Detection (n = 134)", fontsize=13, fontweight="bold", y=0.97)
plt.tight_layout(rect=[0, 0.02, 1, 0.94])
fig.savefig("/content/figure_2_taxonomy.png", dpi=300, bbox_inches="tight")
display(fig)
plt.close(fig)
