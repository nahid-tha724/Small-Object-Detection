import numpy as np
import matplotlib.pyplot as plt
from IPython.display import display

benchmarks = [
    "VisDrone (96)", "UAVDT (25)", "AI-TOD (11)", "HIT-UAV (10)",
    "DOTA (9)", "TinyPerson (8)", "VEDAI (6)", "DroneVehicle (5)",
    "SeaDronesSee (4)", "URPC (2)", "UATD / MOTfish (1)",
]
cols = ["UAV/Aerial", "Underwater", "Maritime", "Infrared", "Scale Bins", "RGB-IR Pairs", "mAP50/AP_small"]
matrix = np.array([
    [1, 0, 0, 0, 1, 0, 1],
    [1, 0, 0, 0, 0, 0, 1],
    [1, 0, 0, 0, 1, 0, 1],
    [1, 0, 0, 1, 0, 0, 1],
    [1, 0, 0, 0, 0, 0, 1],
    [1, 0, 0, 0, 1, 0, 1],
    [1, 0, 0, 0, 0, 0, 1],
    [1, 0, 0, 1, 0, 1, 1],
    [1, 0, 1, 0, 0, 0, 1],
    [0, 1, 0, 0, 0, 0, 1],
    [0, 1, 0, 0, 0, 0, 1],
])
fig, ax = plt.subplots(figsize=(10, 6))
ax.imshow(matrix, cmap="Blues", aspect="auto", vmin=0, vmax=1.3)
ax.set_xticks(np.arange(len(cols)))
ax.set_xticklabels(cols, rotation=25, ha="right", fontsize=9)
ax.set_yticks(np.arange(len(benchmarks)))
ax.set_yticklabels(benchmarks, fontsize=9)
ax.set_xticks(np.arange(-0.5, len(cols), 1), minor=True)
ax.set_yticks(np.arange(-0.5, len(benchmarks), 1), minor=True)
ax.grid(which="minor", color="#B0BEC5", linestyle="-", linewidth=1)
ax.tick_params(which="minor", bottom=False, left=False)
ax.set_title("Figure 9. Benchmark and Evaluation Coverage Matrix")
plt.tight_layout()
fig.savefig("/content/figure_9_benchmark_matrix.png", dpi=300, bbox_inches="tight")
display(fig)
plt.close(fig)
