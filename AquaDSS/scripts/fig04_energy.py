# scripts/fig04_energy.py
import numpy as np
import matplotlib.pyplot as plt
from config import save, COLOR_LORAWAN, COLOR_NBIOT

# Per-packet energy from datasheet model (Section 4.4.2)
lora_e = 20.00
nbiot_e = 89.97
lora_sd = 1.8   # ±1 SD (representative)
nbiot_sd = 5.4

fig, ax = plt.subplots(figsize=(8, 5))
x = np.arange(2)
values = [lora_e, nbiot_e]
errors = [lora_sd, nbiot_sd]
colors = [COLOR_LORAWAN, COLOR_NBIOT]

bars = ax.bar(x, values, yerr=errors, capsize=6, width=0.52,
              color=colors, alpha=0.85, edgecolor="#1D3557")
ax.set_xticks(x)
ax.set_xticklabels(["LoRaWAN\n(SX1276, SF7)", "NB-IoT\n(Quectel BC95)"],
                   fontsize=11.5, fontweight="bold")
ax.set_ylabel("Communication energy per 10-byte packet (mJ)",
              fontsize=11.5, fontweight="bold", labelpad=8)
ax.tick_params(axis="y", labelsize=10.5)
ax.set_ylim(0, 108)
ax.set_title("Figure 4. Energy per 10-byte uplink packet\n(communication energy only)",
             fontsize=13, fontweight="bold", pad=12)

for bar, val, err in zip(bars, values, errors):
    ax.text(bar.get_x() + bar.get_width()/2, val + err + 2.5,
            f"{val:.2f} mJ", ha="center", fontsize=11, fontweight="bold")

# Annotate the 4.5x advantage
ax.annotate("4.5× advantage", xy=(1, nbiot_e), xytext=(0.35, 68),
            arrowprops=dict(arrowstyle="->", lw=1.6, color="#1D3557"),
            fontsize=11, fontweight="bold", color="#1D3557")

save(fig, "fig04_energy.png")
