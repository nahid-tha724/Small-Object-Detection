import matplotlib.pyplot as plt
from IPython.display import display

fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(14, 4.8))

ax1.plot([0, 39.7, 61.3], [92.0, 96.5, 98.18], marker="o", color="#1565C0", label="UGS-YOLO_SP [122] (reported)")
ax1.scatter([56.9], [43.7], marker="^", s=90, color="#E65100", label="DUST-YOLO [39] (pruned+QAT)")
ax1.set_xlabel("Reported Reduction / Ratio (%)")
ax1.set_ylabel("Accuracy (mAP50 %)")
ax1.set_title("Pruning & Accuracy")
ax1.legend(fontsize=7.8)
ax1.grid(True, linestyle=":", alpha=0.6)

precisions = ["FP32", "FP16", "INT8/FP16\nHybrid"]
acc_vals = [43.0, 43.5, 43.7]
ax2.bar(precisions, acc_vals, color=["#90A4AE", "#42A5F5", "#1E88E5"])
ax2.set_ylim(0, 60)
ax2.set_ylabel("VisDrone mAP50 (%)")
ax2.set_title("Quantization Precision")
ax2.grid(axis="y", linestyle=":", alpha=0.6)

devices = ["Jetson Orin NX\nDUST-YOLO [39]", "Jetson Xavier NX\nPowerLite V2 [96]", "Jetson Orin Nano\nYOLO11n-TOD [50]"]
latencies = [36.3, 16.8, 31.1]
ax3.barh(devices, latencies, color=["#2E7D32", "#43A047", "#66BB6A"])
ax3.set_xlabel("Latency (ms / frame)")
ax3.set_title("Measured Device Latency")
ax3.grid(axis="x", linestyle=":", alpha=0.6)

plt.suptitle("Figure 7. Compression, Accuracy, and Latency Trade-Offs", fontsize=12.5, fontweight="bold")
plt.tight_layout(rect=[0, 0, 1, 0.93])
fig.savefig("/content/figure_7_compression_tradeoff.png", dpi=300, bbox_inches="tight")
display(fig)
plt.close(fig)
