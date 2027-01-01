import matplotlib.pyplot as plt
from IPython.display import display

gaps = [
    "1. Scale-explicit eval", "2. Domain benchmarks", "3. Hardware efficiency", "4. Statistical rigor",
    "5. Robustness & transfer", "6. Compression co-design", "7. Multimodal fusion", "8. Annotation quality",
    "9. Field deployment", "10. Theory & ablation",
]
horizons = ["Next 12 Months", "1-3 Years", "3-5 Years"]
cells = [
    ["Scale reporting checklist", "Shared benchmark splits", "Standardized leaderboards"],
    ["Dataset audit & gaps", "Open underwater/thermal sets", "Multi-site public servers"],
    ["Min efficiency schema", "Multi-device latency suite", "Energy-aware CI benchmarks"],
    ["Multi-seed guidance", "CI & variance reporting", "Reproducibility mandates"],
    ["Stress-test protocol", "Zero-shot transfer suites", "Cross-season benchmarks"],
    ["Pruning/QAT reporting", "Mixed-precision toolkits", "Hardware-NAS co-design"],
    ["Modality dropout tests", "Alignment-aware fusion", "Uncertainty-gated sensors"],
    ["Label QC guidelines", "Re-annotated benchmarks", "Noise-robust metrics"],
    ["Field telemetry schema", "Longitudinal UAV/ROV trials", "Mission-cost validation"],
    ["Factorial ablation guide", "Stride/scale theory notes", "Unified scale theory"],
]
fig, ax = plt.subplots(figsize=(13, 7.5))
ax.axis("off")
table = ax.table(cellText=cells, rowLabels=gaps, colLabels=horizons, loc="center", cellLoc="center")
table.auto_set_font_size(False)
table.set_fontsize(8.8)
table.scale(1.15, 2.0)

for (r, c), cell in table.get_celld().items():
    if r == 0:
        cell.set_facecolor("#263238")
        cell.set_text_props(color="white", fontweight="bold")
    elif c == -1:
        cell.set_facecolor("#ECEFF1")
        cell.set_text_props(fontweight="bold")
    else:
        cell.set_facecolor("#FFFFFF")

plt.title("Figure 12. Ten-Gap Research Roadmap Across Time Horizons", fontsize=12.5, fontweight="bold", pad=16)
plt.tight_layout()
fig.savefig("/content/figure_12_research_roadmap.png", dpi=300, bbox_inches="tight")
display(fig)
plt.close(fig)
