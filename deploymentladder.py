import matplotlib.pyplot as plt
from IPython.display import display

levels = ["Level 0\nProxy only", "Level 1\nEmbedded bench", "Level 2\nEnd-to-end", "Level 3\nField trial", "Level 4\nOperational"]
counts = [103, 21, 7, 3, 0]
examples = ["Majority of corpus", "[12], [50], [55], [96]", "[68], [39]", "[71], [40], [134]", "None in corpus"]

fig, ax = plt.subplots(figsize=(10.5, 5.5))
bars = ax.bar(levels, counts, color=["#90A4AE", "#42A5F5", "#1E88E5", "#2E7D32", "#CFD8DC"], edgecolor="#333333")
for bar, c, ex in zip(bars, counts, examples):
    ax.text(bar.get_x() + bar.get_width() / 2, c + 2.5, f"n={c}\n{ex}", ha="center", va="bottom", fontsize=8.8)

ax.set_ylim(0, 125)
ax.set_ylabel("Studies (n = 134)")
ax.set_title("Figure 11. Deployment Evidence Ladder Across Included Studies")
ax.grid(axis="y", linestyle=":", alpha=0.6)
plt.tight_layout()
fig.savefig("/content/figure_11_deployment_ladder.png", dpi=300, bbox_inches="tight")
display(fig)
plt.close(fig)
