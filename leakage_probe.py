"""
Detect which individual feature columns are deterministic predictors of the label.
For each column, train a 1-feature DecisionTree (depth=5) and report accuracy.
A column with accuracy ~1.0 is a leakage source.
"""
from pathlib import Path
import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import cross_val_score, StratifiedKFold
from sklearn.preprocessing import LabelEncoder

DATA = Path(r"E:\IUP\data\fishpond_dataset_multiclass_2153.csv")
df = pd.read_csv(DATA)

y = LabelEncoder().fit_transform(df["class"].astype(str))

SENSORS = ["orp_mV", "ec_uScm", "tds_mgL", "turbidity_NTU", "temp_C", "pH", "do_mgL"]
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

print(f"{'Column':<18}  {'CV accuracy':>12}  Verdict")
print("-" * 50)
for col in SENSORS:
    X = df[[col]].values
    scores = cross_val_score(DecisionTreeClassifier(max_depth=5, random_state=42),
                             X, y, cv=cv, scoring="accuracy")
    mean = scores.mean()
    verdict = "LEAK" if mean > 0.97 else ("strong" if mean > 0.80 else "ok")
    print(f"{col:<18}  {mean:>12.4f}  {verdict}")

# Also check class-conditional distributions to see where the boundary is
print("\nPer-class ranges for each sensor (min / median / max):")
for col in SENSORS:
    print(f"\n{col}:")
    for cls in sorted(df["class"].unique()):
        s = df[df["class"] == cls][col]
        print(f"  {cls:<8}  min={s.min():>8.2f}  med={s.median():>8.2f}  max={s.max():>8.2f}")