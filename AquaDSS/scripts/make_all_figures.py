# scripts/make_all_figures.py
import subprocess, sys

SCRIPTS = [
    "fig01_architecture.py",
    "fig02_workflow.py",
    "fig03_latency.py",
    "fig04_energy.py",
    "fig05_model_comparison.py",
    "fig06_confusion_matrix.py",
    "fig07_feature_importance.py",
    "fig08_sensitivity.py",
    "fig09_dss_interface.py",
]

for s in SCRIPTS:
    print(f"\n=== Running {s} ===")
    r = subprocess.run([sys.executable, s])
    if r.returncode != 0:
        print(f"FAILED: {s}")