# scripts/fig02_workflow.py
import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
from config import save

fig, ax = plt.subplots(figsize=(11, 3.5))
ax.set_xlim(0, 11)
ax.set_ylim(0, 3.5)
ax.axis("off")

steps = [
    ("1. Acquire\n15-min interval\n7 parameters", "solid", "#A8DADC"),
    ("2. Classify\nRandom Forest\nleakage-audited", "solid", "#A8DADC"),
    ("3. Transmit\nLoRaWAN (default)\nor NB-IoT", "dashed", "#FFE5D9"),
    ("4. Gateway\nforward to DSS\n(proposed)", "dotted", "#F1FAEE"),
    ("5. Display\nstatus card\n+ action directive", "solid", "#A8DADC"),
    ("6. Farmer\nintervention\n(open-loop)", "dotted", "#F1FAEE"),
]

x_positions = [0.3, 2.1, 3.9, 5.7, 7.5, 9.3]
for (text, style, color), x in zip(steps, x_positions):
    ls = {"solid": "-", "dashed": "--", "dotted": ":"}[style]
    rect = mpatches.FancyBboxPatch((x, 1.4), 1.6, 1.0,
        boxstyle="round,pad=0.05,rounding_size=0.12",
        linewidth=1.6, edgecolor="#1D3557", facecolor=color, linestyle=ls)
    ax.add_patch(rect)
    ax.text(x + 0.8, 1.9, text, ha="center", va="center", fontsize=8.5)

for i in range(len(steps) - 1):
    ax.annotate("", xy=(x_positions[i+1], 1.9),
                xytext=(x_positions[i] + 1.6, 1.9),
                arrowprops=dict(arrowstyle="->", lw=1.6, color="#1D3557"))

legend_elems = [
    mpatches.Patch(facecolor="#A8DADC", edgecolor="#1D3557", linestyle="-",
                   label="Implemented"),
    mpatches.Patch(facecolor="#FFE5D9", edgecolor="#1D3557", linestyle="--",
                   label="Simulated"),
    mpatches.Patch(facecolor="#F1FAEE", edgecolor="#1D3557", linestyle=":",
                   label="Proposed"),
]
ax.legend(handles=legend_elems, loc="lower center", ncol=3, frameon=False)
ax.set_title("Figure 2. AquaEdge-DSS Operational Workflow", fontsize=12, pad=10)
save(fig, "fig02_workflow.png")