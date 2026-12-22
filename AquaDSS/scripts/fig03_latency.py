# scripts/fig03_latency.py
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from config import save, COLOR_LORAWAN, COLOR_NBIOT

np.random.seed(42)
N = 5000

# Log-normal samples; median = exp(mu)
lora = np.random.lognormal(mean=np.log(50.0), sigma=0.35, size=N)
nbiot = np.random.lognormal(mean=np.log(20.0), sigma=0.25, size=N)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.8))

# Histogram with KDE
sns.histplot(lora, bins=60, stat="density", color=COLOR_LORAWAN,
             alpha=0.55, label=f"LoRaWAN (mean {lora.mean():.2f} ms)", ax=ax1)
sns.histplot(nbiot, bins=60, stat="density", color=COLOR_NBIOT,
             alpha=0.55, label=f"NB-IoT (mean {nbiot.mean():.2f} ms)", ax=ax1)
ax1.set_xlabel("Uplink latency (ms)", fontsize=11.5, fontweight="bold", labelpad=6)
ax1.set_ylabel("Density", fontsize=11.5, fontweight="bold", labelpad=6)
ax1.set_title("(a) Latency distribution", fontsize=12, fontweight="bold", pad=10)
ax1.tick_params(axis="both", labelsize=10.5)
ax1.legend(fontsize=10.5)

# Boxplot (using tick_labels to avoid Matplotlib 3.9+ deprecation warning)
bp = ax2.boxplot([lora, nbiot], tick_labels=["LoRaWAN", "NB-IoT"],
                 patch_artist=True, showfliers=False)
for patch, color in zip(bp["boxes"], [COLOR_LORAWAN, COLOR_NBIOT]):
    patch.set_facecolor(color)
    patch.set_alpha(0.7)
for i, d in enumerate([lora, nbiot], start=1):
    q1, med, q3 = np.percentile(d, [25, 50, 75])
    p95 = np.percentile(d, 95)
    ax2.text(i, p95 + 1.5, f"P95 = {p95:.1f} ms", ha="center", va="bottom",
             fontsize=10.5, fontweight="bold", color="#1D3557")
ax2.set_ylabel("Uplink latency (ms)", fontsize=11.5, fontweight="bold", labelpad=6)
ax2.set_title("(b) Latency boxplot", fontsize=12, fontweight="bold", pad=10)
ax2.tick_params(axis="y", labelsize=10.5)
ax2.tick_params(axis="x", labelsize=11)
for label in ax2.get_xticklabels():
    label.set_fontweight("bold")
ax2.set_ylim(top=ax2.get_ylim()[1] * 1.08)

fig.suptitle("Figure 3. Latency distribution and boxplot (Monte Carlo n = 5,000)",
             fontsize=13.5, fontweight="bold", y=1.02)
save(fig, "fig03_latency.png")

print(f"LoRaWAN mean={lora.mean():.2f} ms; NB-IoT mean={nbiot.mean():.2f} ms")
print(f"LoRaWAN median={np.median(lora):.2f} ms; NB-IoT median={np.median(nbiot):.2f} ms")
