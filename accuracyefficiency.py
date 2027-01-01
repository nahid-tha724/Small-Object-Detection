import matplotlib.pyplot as plt
from IPython.display import display

fig, (ax_gpu, ax_edge, ax_sup) = plt.subplots(1, 3, figsize=(14, 5))

for label, ms, map50 in [("HSF-Net [48] (RTX 3090)", 7.6, 46.4), ("PDFN [56] (reported)", 8.1, 42.63)]:
    ax_gpu.scatter(ms, map50, s=110, color="#1976D2")
    ax_gpu.annotate(label, (ms, map50), xytext=(5, 5), textcoords="offset points", fontsize=8)
ax_gpu.set_xlabel("Latency (ms)")
ax_gpu.set_ylabel("mAP50 (%)")
ax_gpu.set_title("Desktop / Reported GPU")
ax_gpu.grid(True, linestyle=":", alpha=0.6)

for label, ms, map50 in [
    ("PowerLite V2 [96] (Xavier NX)", 16.8, 95.2),
    ("YOLO11n-TOD [50] (Orin Nano)", 31.1, 45.0),
    ("DUST-YOLO [39] (Orin NX)", 36.3, 43.7),
    ("LUIM-YOLO [49] (Orin FP32)", 88.19, 50.0),
]:
    ax_edge.scatter(ms, map50, s=110, color="#2E7D32")
    ax_edge.annotate(label, (ms, map50), xytext=(5, 5), textcoords="offset points", fontsize=8)
ax_edge.set_xlabel("Latency (ms)")
ax_edge.set_ylabel("mAP50 (%)")
ax_edge.set_title("Embedded Hardware")
ax_edge.grid(True, linestyle=":", alpha=0.6)

for label, params, map50 in [("DAA-YOLOv8s [68]", 3.29, 52.7), ("AFWD-Net [114]", 15.70, 49.3), ("RSAB-DETR [132]", 14.24, 86.21)]:
    ax_sup.scatter(params, map50, s=110, facecolors="none", edgecolors="#D84315", linewidths=1.8)
    ax_sup.annotate(label, (params, map50), xytext=(5, 5), textcoords="offset points", fontsize=8)
ax_sup.set_xlabel("Parameters (M)")
ax_sup.set_ylabel("mAP50 (%)")
ax_sup.set_title("Params-Only Supplementary")
ax_sup.grid(True, linestyle=":", alpha=0.6)

plt.suptitle("Figure 8. Accuracy-Efficiency Frontier by Hardware Regime", fontsize=12.5, fontweight="bold")
plt.tight_layout(rect=[0, 0, 1, 0.93])
fig.savefig("/content/figure_8_pareto_frontier.png", dpi=300, bbox_inches="tight")
display(fig)
plt.close(fig)
