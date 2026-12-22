# scripts/fig01_architecture.py
import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
from config import save

fig, ax = plt.subplots(figsize=(12, 7))
ax.set_xlim(0, 12)
ax.set_ylim(0, 7)
ax.axis("off")

def box(x, y, w, h, text, style="solid", color="#DCE9F5"):
    ls = {"solid": "-", "dashed": "--", "dotted": ":"}[style]
    rect = mpatches.FancyBboxPatch((x, y), w, h,
        boxstyle="round,pad=0.05,rounding_size=0.15",
        linewidth=1.8, edgecolor="#1D3557", facecolor=color, linestyle=ls)
    ax.add_patch(rect)
    ax.text(x + w/2, y + h/2, text, ha="center", va="center",
            fontsize=11, wrap=True)

def arrow(x1, y1, x2, y2, label=None, dx=0, dy=0):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="->", lw=1.8, color="#1D3557"))
    if label:
        mid_x, mid_y = (x1 + x2) / 2 + dx, (y1 + y2) / 2 + dy
        ax.text(
            mid_x,
            mid_y,
            label,
            ha="center",
            va="center",
            fontsize=10.5,
            fontweight="bold",
            style="italic",
            color="#1D3557",
            bbox=dict(
                boxstyle="round,pad=0.25",
                facecolor="white",
                edgecolor="none",
            ),
        )

# Layer 1: Sensor acquisition (proposed physical, dataset-based schema)
box(0.5, 4.6, 2.2, 1.4,
    "Sensors\nORP · EC · TDS\nTurbidity · Temp\npH · DO",
    style="dotted", color="#F1FAEE")

# Layer 2: Edge intelligence (implemented)
box(3.2, 4.6, 2.4, 1.4,
    "Edge Intelligence\nRandom Forest\nXGBoost\n(leakage-audited)",
    style="solid", color="#A8DADC")

# Layer 3: Telecommunications (simulated)
box(6.1, 4.6, 2.4, 1.4,
    "Telecommunications\nLoRaWAN SX1276\nvs NB-IoT BC95\n(Monte Carlo n=5,000)",
    style="dashed", color="#FFE5D9")

# Layer 4: Gateway / backhaul (proposed)
box(9.0, 4.6, 2.5, 1.4,
    "Gateway / Backhaul\nLoRaWAN gateway\nNB-IoT cellular\n(proposed)",
    style="dotted", color="#F1FAEE")

# Layer 5: Mobile DSS (implemented)
box(3.2, 2.2, 2.4, 1.4,
    "Mobile DSS\nReact Native\nTilapia thresholds\nAction directives",
    style="solid", color="#A8DADC")

# Layer 6: Farmer intervention (proposed)
box(6.1, 2.2, 2.4, 1.4,
    "Farmer Intervention\nAerator activation\nFeeding adjustment\n(open-loop)",
    style="dotted", color="#F1FAEE")

# Data-store: dataset (implemented)
box(3.2, 0.2, 2.4, 1.0,
    "Benchmark Dataset\nMutiara et al. (2026)\nn = 2,153",
    style="solid", color="#DCE9F5")

# Arrows
arrow(2.7, 5.3, 3.2, 5.3, "features")
arrow(5.6, 5.3, 6.1, 5.3, "payload")
arrow(8.5, 5.3, 9.0, 5.3, "uplink")
arrow(10.25, 4.6, 10.25, 3.6)
arrow(10.25, 3.6, 5.6, 2.9, "backhaul", dx=0.895, dy=0.124)  # Aligned at x = 8.75 with "uplink"
arrow(5.6, 2.9, 6.1, 2.9, "alert")
arrow(4.4, 1.2, 4.4, 2.2, "train")
arrow(4.4, 4.6, 4.4, 3.6, "model")

# Legend
legend_elems = [
    mpatches.Patch(facecolor="#A8DADC", edgecolor="#1D3557", linestyle="-",
                   label="Implemented and tested"),
    mpatches.Patch(facecolor="#FFE5D9", edgecolor="#1D3557", linestyle="--",
                   label="Simulated"),
    mpatches.Patch(facecolor="#F1FAEE", edgecolor="#1D3557", linestyle=":",
                   label="Proposed (future work)"),
]
ax.legend(handles=legend_elems, loc="lower left", frameon=True, fontsize=10.5)

ax.set_title("Figure 1. AquaEdge-DSS System Architecture", fontsize=14, fontweight="bold", pad=12)
save(fig, "fig01_architecture.png")

