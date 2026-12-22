# scripts/fig09_dss_interface.py
import numpy as np
import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
from config import save

fig, ax = plt.subplots(figsize=(5.2, 8.8))
ax.set_xlim(0, 4.5)
ax.set_ylim(0, 8)
ax.axis("off")

# Phone frame
phone = mpatches.FancyBboxPatch((0.15, 0.15), 4.2, 7.7,
    boxstyle="round,pad=0.02,rounding_size=0.35",
    linewidth=2.5, edgecolor="#1D3557", facecolor="#F8F9FA")
ax.add_patch(phone)

# App title bar
title = mpatches.FancyBboxPatch((0.3, 7.0), 3.9, 0.6,
    boxstyle="round,pad=0.02,rounding_size=0.12",
    linewidth=1.5, edgecolor="#1D3557", facecolor="#1D3557")
ax.add_patch(title)
ax.text(2.25, 7.3, "AquaEdge DSS", ha="center", va="center",
        fontsize=15, color="white", fontweight="bold")

# Status card (Critical state)
status = mpatches.FancyBboxPatch((0.3, 5.85), 3.9, 0.95,
    boxstyle="round,pad=0.02,rounding_size=0.15",
    linewidth=2, edgecolor="#E63946", facecolor="#FFE5E5")
ax.add_patch(status)
ax.text(2.25, 6.55, "STATUS: CRITICAL", ha="center", va="center",
        fontsize=14, color="#E63946", fontweight="bold")
ax.text(2.25, 6.12, "Activate aerator immediately",
        ha="center", va="center", fontsize=11.5, color="#1D3557",
        style="italic", fontweight="bold")

# Four metric cards
cards = [
    ("DO", "3.2 mg/L", "Critical", "#E63946"),
    ("pH", "7.1",       "Normal",   "#2A9D8F"),
    ("Temp", "26.4 °C", "Normal",   "#2A9D8F"),
    ("TAN", "0.62 mg/L","Critical", "#E63946"),
]
positions = [(0.3, 4.6), (2.3, 4.6), (0.3, 3.45), (2.3, 3.45)]
for (label, value, status_txt, color), (x, y) in zip(cards, positions):
    card = mpatches.FancyBboxPatch((x, y), 1.9, 0.9,
        boxstyle="round,pad=0.02,rounding_size=0.12",
        linewidth=1.8, edgecolor=color, facecolor="white")
    ax.add_patch(card)
    ax.text(x + 0.14, y + 0.66, label, fontsize=10.5, color="#1D3557",
            fontweight="bold")
    ax.text(x + 0.14, y + 0.37, value, fontsize=12.5, color="#1D3557",
            fontweight="bold")
    ax.text(x + 0.14, y + 0.10, status_txt, fontsize=9.5, color=color,
            fontweight="bold")

# Rolling history (20 samples) — simulated series
rng = np.random.default_rng(42)
hist_do = 3.0 + np.cumsum(rng.normal(0.05, 0.15, 20))
hist_do = np.clip(hist_do, 2.0, 6.0)

hist_box = mpatches.FancyBboxPatch((0.3, 1.3), 3.9, 1.9,
    boxstyle="round,pad=0.02,rounding_size=0.12",
    linewidth=1.8, edgecolor="#1D3557", facecolor="white")
ax.add_patch(hist_box)
ax.text(0.45, 2.98, "Rolling history (20 samples)",
        fontsize=10.5, color="#1D3557", fontweight="bold")

ax_hist = fig.add_axes([0.19, 0.20, 0.70, 0.17])
ax_hist.plot(hist_do, color="#2E86AB", lw=1.8)
ax_hist.axhline(4.0, color="#E63946", linestyle="--", lw=1.4)
ax_hist.fill_between(range(len(hist_do)), hist_do, 4.0,
                     where=(hist_do < 4.0), color="#E63946", alpha=0.25)
ax_hist.set_xticks([])
ax_hist.set_yticks([3, 4, 5])
ax_hist.set_ylabel("DO (mg/L)", fontsize=9.5, fontweight="bold")
ax_hist.tick_params(labelsize=9)
ax_hist.grid(alpha=0.3)

# Footer
ax.text(2.25, 0.45, "All classification on-device · No cloud dependency",
        ha="center", va="center", fontsize=9.5, color="#6C757D",
        style="italic", fontweight="bold")

ax.set_title("Figure 9. AquaEdge DSS mobile interface\n(Critical state)",
             fontsize=13, fontweight="bold", pad=14)
save(fig, "fig09_dss_interface.png")
