import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from IPython.display import display

panels = [
    ("(a) UAV / Aerial (VisDrone)", "96/134 abstracts", "Dense vehicles, pedestrians, cyclists", "GT vs Pred @ P2/stride-4; FP/FN visible"),
    ("(b) Maritime (SeaDronesSee)", "4/134 abstracts", "Small vessels, swimmers, glare, waves", "GT vs Pred @ directional attention; FP/FN visible"),
    ("(c) Underwater (URPC / UATD)", "6 studies total", "Benthic organisms, sonar targets, turbidity", "GT vs Pred @ enhancement/NWD; FP/FN visible"),
    ("(d) Infrared / Thermal", "13 studies total", "Low-contrast birds, hotspots, RGB-T shift", "GT vs Pred @ adaptive fusion; FP/FN visible"),
]

fig, axes = plt.subplots(2, 2, figsize=(12, 8))
for ax, (title, count, desc, note) in zip(axes.flat, panels):
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 7)
    ax.set_facecolor("#ECEFF1")
    ax.add_patch(Rectangle((0.8, 1.3), 8.4, 4.4, fill=False, edgecolor="#455A64", linestyle="--", linewidth=1.5))
    ax.text(5.0, 4.3, "Original Benchmark Plate Required", ha="center", va="center", fontsize=11, fontweight="bold", color="#263238")
    ax.text(5.0, 3.4, f"{count}  |  {desc}", ha="center", va="center", fontsize=9.2, color="#37474F")
    ax.text(5.0, 2.3, note, ha="center", va="center", fontsize=8.5, color="#546E7A")
    ax.set_title(title, fontsize=10.5, fontweight="bold")
    ax.set_xticks([])
    ax.set_yticks([])

plt.suptitle("Figure 3. Domain Detection Output Plate Specification (No Synthetic Imagery)", fontsize=12.5, fontweight="bold")
plt.tight_layout(rect=[0, 0, 1, 0.95])
fig.savefig("/content/figure_3_detection_plate.png", dpi=300, bbox_inches="tight")
display(fig)
plt.close(fig)
