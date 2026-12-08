"""
2. ROW SAMPLING IN RANDOM FOREST (Bootstrap / Bagging)
Each tree is trained on a random sample of rows drawn WITH replacement.
Rows not picked for a tree = Out-Of-Bag (OOB) rows -> used for OOB score.
"""
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import cross_val_score

# ---- Part A: Manual bootstrap sampling on a tiny dataset ----
df = pd.DataFrame({
    "Age":    [25, 32, 47, 51, 62, 23, 44, 36, 29, 58],
    "Income": [30, 45, 60, 52, 80, 25, 70, 40, 35, 75],
    "Buy":    [0, 0, 1, 1, 1, 0, 1, 0, 0, 1],
})
print("Original data:\n", df)

rng = np.random.default_rng(0)
n_trees = 5
counts = np.zeros((n_trees, len(df)), dtype=int)
for t in range(n_trees):
    idx = rng.choice(len(df), size=len(df), replace=True)   # bootstrap
    counts[t] = np.bincount(idx, minlength=len(df))
    oob = sorted(set(range(len(df))) - set(idx))
    print(f"\nTree {t+1} rows picked: {sorted(idx)}  | OOB rows: {oob}")

# ---- Part B: Row sampling inside sklearn ----
X, y = load_iris(return_X_y=True)
rf = RandomForestClassifier(n_estimators=100, bootstrap=True, oob_score=True,
                            max_samples=0.7,   # each tree sees 70% of rows
                            random_state=42).fit(X, y)
print("\nOOB score (max_samples=0.7):", round(rf.oob_score_, 3))

# Effect of max_samples (fraction of rows per tree)
fractions = [0.1, 0.2, 0.3, 0.5, 0.7, 0.9, 1.0]
scores = [cross_val_score(RandomForestClassifier(n_estimators=100, max_samples=f,
                          random_state=42), X, y, cv=5).mean() for f in fractions]

# ---- Visualization ----
fig, ax = plt.subplots(1, 2, figsize=(14, 5))
sns.heatmap(counts, annot=True, cmap="YlOrRd", cbar_kws={"label": "times picked"},
            xticklabels=[f"R{i}" for i in range(len(df))],
            yticklabels=[f"Tree {i+1}" for i in range(n_trees)], ax=ax[0])
ax[0].set_title("Bootstrap row sampling (0 = Out-Of-Bag row)")

sns.lineplot(x=fractions, y=scores, marker="o", ax=ax[1])
ax[1].set(xlabel="max_samples (fraction of rows per tree)", ylabel="CV accuracy",
          title="Effect of row sampling size on accuracy")
plt.tight_layout()
plt.savefig("plots/02_row_sampling_rf.png", dpi=100)
plt.show()
