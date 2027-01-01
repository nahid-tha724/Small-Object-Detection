import numpy as np
import matplotlib.pyplot as plt
from IPython.display import display

bins = ["Very Tiny\n(<=16 px)", "Tiny\n(16-24 px)", "Small\n(<=32 px)", "Medium"]
domains = {
    "UAV / Aerial (AFWD-Net [114])": [np.nan, np.nan, 22.8, np.nan],
    "Underwater (Reported mAP50)": [np.nan, np.nan, np.nan, np.nan],
    "Maritime (Reported AP/mAP50)": [np.nan, np.nan, np.nan, np.nan],
    "Infrared / Thermal (Reported mAP)": [np.nan, np.nan, np.nan, np.nan],
}
x = np.arange(len(bins))
width = 0.18

fig, ax = plt.subplots(figsize=(10, 5.5))
for i, (label, vals) in enumerate(domains.items()):
    offsets = x + (i - 1.5) * width
    bars = ax.bar(offsets, vals, width=width, label=label)
    for bar, v in zip(bars, vals):
        if not np.isnan(v):
            ax.text(bar.get_x() + bar.get_width() / 2, v + 0.8, f"{v:.1f}", ha="center", va="bottom", fontsize=8.5)

ax.set_xticks(x)
ax.set_xticklabels(bins)
ax.set_ylim(0, 35)
ax.set_ylabel("Reported Scale-Stratified Score (AP / mAP)")
ax.set_title("Figure 4. Scale-Wise Performance Across Domains (Unreported Bins Blank)")
ax.legend(loc="upper right", fontsize=8.5)
ax.grid(axis="y", linestyle=":", alpha=0.6)
plt.tight_layout()
fig.savefig("/content/figure_4_scale_performance.png", dpi=300, bbox_inches="tight")
display(fig)
plt.close(fig)
