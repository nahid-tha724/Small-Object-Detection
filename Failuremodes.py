import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from IPython.display import display

cases = [
    ("Missed Tiny Object in Clutter", "VisDrone / Aerial UAV", "Small stride / NMS suppression"),
    ("False Positive on Background", "Maritime / Water Surface", "Glare, waves, or wake artifacts"),
    ("Missed Object Under Occlusion", "Dense UAV / Traffic", "Overlap with larger instances"),
    ("Blur / Low-Light Degradation", "Thermal / Underwater", "Turbidity, motion blur, rank shift [78]"),
]
fig, axes = plt.subplots(2, 2, figsize=(12, 8))
for ax, (mode, dataset, cause) in zip(axes.flat, cases):
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 7)
    ax.set_facecolor("#F5F5F5")
    ax.add_patch(Rectangle((0.8, 1.4), 8.4, 4.2, fill=False, edgecolor="#C62828", linestyle="--", linewidth=1.5))
    ax.text(5.0, 4.2, mode, ha="center", va="center", fontsize=10.5, fontweight="bold", color="#B71C1C")
    ax.text(5.0, 3.1, f"Domain/Dataset: {dataset}", ha="center", va="center", fontsize=9.2, color="#212121")
    ax.text(5.0, 2.2, f"Mechanism: {cause}", ha="center", va="center", fontsize=8.8, color="#424242")
    ax.set_xticks([])
    ax.set_yticks([])

plt.suptitle("Figure 10. Failure Modes of Small-Object Detectors (Evidence Plate)", fontsize=12.5, fontweight="bold")
plt.tight_layout(rect=[0, 0, 1, 0.95])
fig.savefig("/content/figure_10_failure_modes.png", dpi=300, bbox_inches="tight")
display(fig)
plt.close(fig)
