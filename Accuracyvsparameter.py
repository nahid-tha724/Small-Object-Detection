import matplotlib.pyplot as plt
from IPython.display import display

models = [
    ("YOLO-PowerLite V2 [96]", 0.97, 95.2, 2.8, True),
    ("LUIM-YOLO [49]", 1.36, 50.0, None, True),
    ("YOLO11n-TOD [50]", 2.65, 45.0, 13.3, True),
    ("RED-YOLO [60]", 2.80, 87.3, 9.7, False),
    ("DAA-YOLOv8s [68]", 3.29, 52.7, 28.6, True),
    ("HSF-Net [48]", 3.60, 46.4, 39.5, False),
    ("AFWD-Net Student [114]", 7.20, 48.0, None, False),
    ("PDFN [56]", 8.90, 42.63, 21.8, False),
    ("RSAB-DETR [132]", 14.24, 86.21, None, False),
    ("AFWD-Net Full [114]", 15.70, 49.3, None, False),
]
fig, ax = plt.subplots(figsize=(10.5, 6))
for name, params, map50, gflops, onboard in models:
    size = (gflops * 12) if gflops is not None else 90
    if onboard:
        ax.scatter(params, map50, s=size, facecolors="#1976D2", edgecolors="#0D47A1", linewidths=1.5, alpha=0.85)
    else:
        ax.scatter(params, map50, s=size, facecolors="none", edgecolors="#0D47A1", linewidths=1.8)
    ax.annotate(name, (params, map50), textcoords="offset points", xytext=(6, 4), fontsize=8.3)

ax.scatter([], [], s=180, facecolors="#1976D2", edgecolors="#0D47A1", linewidths=1.5, label="Onboard latency measured (filled)")
ax.scatter([], [], s=180, facecolors="none", edgecolors="#0D47A1", linewidths=1.8, label="No onboard latency in abstract (hollow)")

ax.set_xlabel("Parameters (Millions)")
ax.set_ylabel("Reported mAP50 (%)")
ax.set_title("Figure 6. Accuracy vs. Parameter Count for Representative Detectors")
ax.legend(loc="lower right", fontsize=8.5)
ax.grid(True, linestyle=":", alpha=0.6)
plt.tight_layout()
fig.savefig("/content/figure_6_accuracy_vs_params.png", dpi=300, bbox_inches="tight")
display(fig)
plt.close(fig)
