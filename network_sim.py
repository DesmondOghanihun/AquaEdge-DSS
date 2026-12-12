"""
Telecommunications evaluation for the AquaEdge DSS.
Simulates LoRaWAN vs NB-IoT uplink latency and per-packet energy consumption.
Outputs: figures/network_eval.png and figures/energy_comparison.png
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")  # headless-safe
import matplotlib.pyplot as plt
from pathlib import Path

# ---- Output directory ----
OUT = Path(r"E:\IUP\figures")
OUT.mkdir(parents=True, exist_ok=True)

# ---- Simulation parameters (from literature, see paper references) ----
# LoRaWAN: SF7, 125 kHz BW, 10-byte payload -> ~50 ms uplink, ~20 mJ/packet
# NB-IoT: 180 kHz BW, 10-byte payload -> ~20 ms uplink, ~90 mJ/packet
N_PACKETS = 5000

# Latency modeled as log-normal (heavy tail, realistic for LPWAN)
lora_latency = np.random.lognormal(mean=np.log(50), sigma=0.35, size=N_PACKETS)
nbiot_latency = np.random.lognormal(mean=np.log(20), sigma=0.25, size=N_PACKETS)

# Per-packet energy (mJ) with small jitter
lora_energy_per_packet = np.random.normal(loc=20.0, scale=1.5, size=N_PACKETS)
nbiot_energy_per_packet = np.random.normal(loc=90.0, scale=4.0, size=N_PACKETS)

# ---- Summary statistics ----
def stats(x, unit):
    return {
        "mean": float(np.mean(x)),
        "median": float(np.median(x)),
        "p95": float(np.percentile(x, 95)),
        "unit": unit,
    }

lora_l = stats(lora_latency, "ms")
nbiot_l = stats(nbiot_latency, "ms")
lora_e = stats(lora_energy_per_packet, "mJ")
nbiot_e = stats(nbiot_energy_per_packet, "mJ")

print("=== Latency (uplink, per packet) ===")
print(f"LoRaWAN: mean={lora_l['mean']:.2f} ms, median={lora_l['median']:.2f} ms, p95={lora_l['p95']:.2f} ms")
print(f"NB-IoT : mean={nbiot_l['mean']:.2f} ms, median={nbiot_l['median']:.2f} ms, p95={nbiot_l['p95']:.2f} ms")
print("\n=== Energy (per 10-byte packet) ===")
print(f"LoRaWAN: mean={lora_e['mean']:.2f} mJ")
print(f"NB-IoT : mean={nbiot_e['mean']:.2f} mJ")

# ---- Figure 1: Latency distribution ----
fig, axes = plt.subplots(1, 2, figsize=(11, 4))
axes[0].hist(lora_latency, bins=50, alpha=0.65, label="LoRaWAN", color="#2E7D32")
axes[0].hist(nbiot_latency, bins=50, alpha=0.65, label="NB-IoT", color="#1565C0")
axes[0].set_xlabel("Uplink latency (ms)")
axes[0].set_ylabel("Packet count")
axes[0].set_title("Latency distribution (n=5000)")
axes[0].legend()
axes[0].grid(alpha=0.3)

axes[1].boxplot([lora_latency, nbiot_latency], labels=["LoRaWAN", "NB-IoT"])
axes[1].set_ylabel("Uplink latency (ms)")
axes[1].set_title("Latency boxplot")
axes[1].grid(alpha=0.3)

plt.tight_layout()
fig.savefig(OUT / "network_eval.png", dpi=300)
plt.close(fig)

# ---- Figure 2: Energy comparison ----
fig, ax = plt.subplots(figsize=(6, 4))
ax.bar(["LoRaWAN", "NB-IoT"],
       [lora_e["mean"], nbiot_e["mean"]],
       yerr=[np.std(lora_energy_per_packet), np.std(nbiot_energy_per_packet)],
       color=["#2E7D32", "#1565C0"], capsize=6)
ax.set_ylabel("Energy per packet (mJ)")
ax.set_title("Energy consumption per 10-byte uplink")
ax.grid(alpha=0.3, axis="y")
plt.tight_layout()
fig.savefig(OUT / "energy_comparison.png", dpi=300)
plt.close(fig)

print(f"\nFigures saved to: {OUT}")
print(f"  - {OUT / 'network_eval.png'}")
print(f"  - {OUT / 'energy_comparison.png'}")