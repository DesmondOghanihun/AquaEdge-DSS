# scripts/fig05_model_comparison.py
import numpy as np
import matplotlib.pyplot as plt
from config import save, COLOR_DUMMY, COLOR_RF, COLOR_XGB

models = ["Dummy\n(majority)", "Random Forest", "XGBoost"]
accuracy = [0.3086, 0.9629, 0.9559]
macro_f1 = [0.0, 0.9602, 0.9521]   # Dummy F1 not defined (dash)

x = np.arange(len(models))
width = 0.38

fig, ax = plt.subplots(figsize=(9, 5))
bars1 = ax.bar(x - width/2, accuracy, width, label="Accuracy",
               color=[COLOR_DUMMY, COLOR_RF, COLOR_XGB], edgecolor="#1D3557")
bars2 = ax.bar(x + width/2, macro_f1, width, label="Macro-F1",
               color=[COLOR_DUMMY, COLOR_RF, COLOR_XGB],
               edgecolor="#1D3557", alpha=0.55, hatch="//")

for bars, vals in [(bars1, accuracy), (bars2, macro_f1)]:
    for bar, v in zip(bars, vals):
        if v > 0:
            ax.text(bar.get_x() + bar.get_width()/2, v + 0.02,
                    f"{v:.4f}", ha="center", fontsize=10, fontweight="bold")

ax.set_xticks(x)
ax.set_xticklabels(models, fontsize=11, fontweight="bold")
ax.set_ylabel("Score", fontsize=12, fontweight="bold")
ax.tick_params(axis="y", labelsize=10.5)
ax.set_ylim(0, 1.12)
ax.set_title("Figure 5. Model comparison under noise-injected protocol (n = 431)",
             fontsize=13, fontweight="bold", pad=12)
ax.legend(fontsize=10.5)

# Annotation for 65.4 pp gain
ax.annotate("+65.4 pp over baseline",
            xy=(1 - width/2, 0.9629), xytext=(0.25, 0.74),
            arrowprops=dict(arrowstyle="->", lw=1.6, color="#1D3557"),
            fontsize=10.5, fontweight="bold", color="#1D3557")

save(fig, "fig05_model_comparison.png")
