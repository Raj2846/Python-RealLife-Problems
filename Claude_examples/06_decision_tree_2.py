"""
6. DECISION TREE - 2 (Overfitting, max_depth, pruning, GridSearch, decision boundary)
"""
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

X, y = make_moons(n_samples=400, noise=0.3, random_state=42)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# ---- (a) Effect of max_depth -> overfitting ----
depths = range(1, 16)
train_acc, test_acc = [], []
for d in depths:
    m = DecisionTreeClassifier(max_depth=d, random_state=0).fit(X_train, y_train)
    train_acc.append(m.score(X_train, y_train))
    test_acc.append(m.score(X_test, y_test))

# ---- (b) Cost-complexity pruning (ccp_alpha) ----
path = DecisionTreeClassifier(random_state=0).cost_complexity_pruning_path(X_train, y_train)
alphas = path.ccp_alphas[:-1]
prune_test = [DecisionTreeClassifier(ccp_alpha=a, random_state=0).fit(X_train, y_train)
              .score(X_test, y_test) for a in alphas]

# ---- (c) Hyper-parameter tuning ----
grid = GridSearchCV(DecisionTreeClassifier(random_state=0),
                    {"criterion": ["gini", "entropy"], "max_depth": [2, 3, 4, 5, 6, 8, None],
                     "min_samples_leaf": [1, 5, 10]}, cv=5).fit(X_train, y_train)
print("Best params:", grid.best_params_)
print("Best test accuracy:", round(grid.score(X_test, y_test), 3))

full = DecisionTreeClassifier(random_state=0).fit(X_train, y_train)
print("Unpruned tree test accuracy:", round(full.score(X_test, y_test), 3),
      "| leaves:", full.get_n_leaves())

# ---- Visualization ----
def boundary(model, ax, title):
    xx, yy = np.meshgrid(np.linspace(-2, 3, 300), np.linspace(-1.5, 2, 300))
    Z = model.predict(np.c_[xx.ravel(), yy.ravel()]).reshape(xx.shape)
    ax.contourf(xx, yy, Z, alpha=0.3, cmap="coolwarm")
    sns.scatterplot(x=X[:, 0], y=X[:, 1], hue=y, palette="coolwarm", edgecolor="k", s=25, ax=ax, legend=False)
    ax.set_title(title)

fig, ax = plt.subplots(2, 2, figsize=(14, 11))
ax[0, 0].plot(depths, train_acc, "o-", label="Train")
ax[0, 0].plot(depths, test_acc, "s-", label="Test")
ax[0, 0].set(xlabel="max_depth", ylabel="Accuracy", title="Overfitting: train vs test accuracy")
ax[0, 0].legend()

ax[0, 1].plot(alphas, prune_test, "o-", color="green")
ax[0, 1].set(xlabel="ccp_alpha", ylabel="Test accuracy", title="Cost-complexity pruning")

boundary(full, ax[1, 0], f"Unpruned tree (overfit) acc={full.score(X_test, y_test):.2f}")
boundary(grid.best_estimator_, ax[1, 1], f"Tuned tree {grid.best_params_}")
plt.tight_layout()
plt.savefig("plots/06_decision_tree_2.png", dpi=100)
plt.show()
