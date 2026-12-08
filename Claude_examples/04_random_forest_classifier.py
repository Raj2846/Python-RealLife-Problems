"""
4. RANDOM FOREST CLASSIFIER IMPLEMENTATION
Dataset: Breast cancer (sklearn built-in)
"""
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
from sklearn.tree import plot_tree

data = load_breast_cancer()
X = pd.DataFrame(data.data, columns=data.feature_names)
y = data.target
print(X.head())
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)

rf = RandomForestClassifier(
    n_estimators=100,        # number of trees
    criterion="gini",
    max_depth=None,
    max_features="sqrt",     # column (feature) sampling at each split
    bootstrap=True,          # row sampling
    oob_score=True,
    random_state=42,
)
rf.fit(X_train, y_train)
y_pred = rf.predict(X_test)
print("Test accuracy:", round(accuracy_score(y_test, y_pred), 3))
print("OOB score    :", round(rf.oob_score_, 3))
print(classification_report(y_test, y_pred, target_names=data.target_names))

# accuracy vs number of trees
n_list = [1, 5, 10, 25, 50, 100, 200]
acc = [accuracy_score(y_test, RandomForestClassifier(n_estimators=n, random_state=42)
                      .fit(X_train, y_train).predict(X_test)) for n in n_list]

# ---------- Visualization ----------
fig, ax = plt.subplots(2, 2, figsize=(15, 11))
imp = pd.Series(rf.feature_importances_, index=X.columns).nlargest(10)
sns.barplot(x=imp.values, y=imp.index, hue=imp.index, palette="viridis", legend=False, ax=ax[0, 0])
ax[0, 0].set_title("Top 10 Feature Importances")

sns.heatmap(confusion_matrix(y_test, y_pred), annot=True, fmt="d", cmap="Blues",
            xticklabels=data.target_names, yticklabels=data.target_names, ax=ax[0, 1])
ax[0, 1].set(title="Confusion Matrix", xlabel="Predicted", ylabel="Actual")

sns.lineplot(x=n_list, y=acc, marker="o", ax=ax[1, 0])
ax[1, 0].set(xscale="log", xlabel="n_estimators", ylabel="Accuracy", title="Accuracy vs number of trees")

plot_tree(rf.estimators_[0], max_depth=2, feature_names=X.columns,
          class_names=data.target_names, filled=True, fontsize=7, ax=ax[1, 1])
ax[1, 1].set_title("One tree from the forest (top 3 levels)")
plt.tight_layout()
plt.savefig("plots/04_random_forest.png", dpi=100)
plt.show()
