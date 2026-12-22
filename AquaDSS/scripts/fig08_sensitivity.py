# scripts/fig08_sensitivity.py
import numpy as np
import matplotlib.pyplot as plt
from config import save, COLOR_LORAWAN, COLOR_NBIOT

intervals = [1, 5, 15, 30, 60]  # minutes
packets_per_day = [1440 / m for m in intervals]

lora_e = 20.00   # mJ per packet
nbiot_e = 89.97

lora_daily = [p * lora_e for p in packets_per_day]
nbiot_daily = [p * nbiot_e for p in packets_per_day]

# Degraded network condition (latency +50%, energy unchanged)
lora_lat_nominal = [53.52] * len(intervals)
nbiot_lat_nominal = [20.63] * len(intervals)
lora_lat_degraded = [53.52 * 1.5] * len(intervals)
nbiot_lat_degraded = [20.63 * 1.5] * len(intervals)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5.2))

# Panel (a): daily communication energy vs reporting interval
ax1.plot(intervals, lora_daily, "o-", color=COLOR_LORAWAN, lw=2.2,
         label="LoRaWAN")
ax1.plot(intervals, nbiot_daily, "s-", color=COLOR_NBIOT, lw=2.2,
         label="NB-IoT")
ax1.set_xscale("log")
ax1.set_yscale("log")
ax1.set_xlim(0.7, 90)
ax1.set_ylim(250, 300000)
ax1.set_xlabel("Reporting interval (min)", fontsize=11.5, fontweight="bold", labelpad=6)
ax1.set_ylabel("Daily communication energy (mJ/day)", fontsize=11.5, fontweight="bold", labelpad=6)
ax1.set_title("(a) Energy vs reporting frequency", fontsize=12, fontweight="bold", pad=10)
ax1.tick_params(axis="both", labelsize=10.5)
ax1.legend(fontsize=10.5)

for x_val, y_val in zip(intervals, lora_daily):
    ax1.annotate(f"{y_val:,.0f}", (x_val, y_val), textcoords="offset points",
                 xytext=(0, -16), fontsize=9.5, fontweight="bold",
                 ha="center", color=COLOR_LORAWAN)
for x_val, y_val in zip(intervals, nbiot_daily):
    ax1.annotate(f"{y_val:,.0f}", (x_val, y_val), textcoords="offset points",
                 xytext=(0, 9), fontsize=9.5, fontweight="bold",
                 ha="center", color=COLOR_NBIOT)

# Panel (b): latency under nominal vs degraded conditions
x = np.arange(len(intervals))
width = 0.35
ax2.bar(x - width/2, lora_lat_nominal, width, color=COLOR_LORAWAN,
        alpha=0.85, label="LoRaWAN nominal")
ax2.bar(x + width/2, nbiot_lat_nominal, width, color=COLOR_NBIOT,
        alpha=0.85, label="NB-IoT nominal")
ax2.bar(x - width/2, lora_lat_degraded, width, color=COLOR_LORAWAN,
        alpha=0.35, hatch="//", label="LoRaWAN degraded")
ax2.bar(x + width/2, nbiot_lat_degraded, width, color=COLOR_NBIOT,
        alpha=0.35, hatch="//", label="NB-IoT degraded")
ax2.axhline(15 * 60 * 1000, color="black", linestyle=":", lw=1.6,
            label="15-min application tolerance")
ax2.set_yscale("log")
ax2.set_ylim(1, 2e7)
ax2.set_xticks(x)
ax2.set_xticklabels([f"{m} min" for m in intervals], fontsize=10.5, fontweight="bold")
ax2.set_ylabel("Mean uplink latency (ms)", fontsize=11.5, fontweight="bold", labelpad=6)
ax2.set_title("(b) Latency under nominal and degraded networks", fontsize=12, fontweight="bold", pad=10)
ax2.tick_params(axis="y", labelsize=10.5)
ax2.legend(fontsize=9.5, ncol=2, loc="upper right")

fig.suptitle("Figure 8. Sensitivity analysis across reporting frequencies and network conditions",
             fontsize=13.5, fontweight="bold", y=1.02)
save(fig, "fig08_sensitivity.png")
