"""
5. DECISION TREE - 1 (Basics)
Small "Play Tennis" style categorical dataset, Gini / Entropy, plot_tree, export_text
"""
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.tree import DecisionTreeClassifier, plot_tree, export_text

df = pd.DataFrame({
    "Outlook":  ["Sunny","Sunny","Overcast","Rain","Rain","Rain","Overcast","Sunny",
                 "Sunny","Rain","Sunny","Overcast","Overcast","Rain"],
    "Temp":     ["Hot","Hot","Hot","Mild","Cool","Cool","Cool","Mild","Cool","Mild",
                 "Mild","Mild","Hot","Mild"],
    "Humidity": ["High","High","High","High","Normal","Normal","Normal","High","Normal",
                 "Normal","Normal","High","Normal","High"],
    "Wind":     ["Weak","Strong","Weak","Weak","Weak","Strong","Strong","Weak","Weak",
                 "Weak","Strong","Strong","Weak","Strong"],
    "Play":     ["No","No","Yes","Yes","Yes","No","Yes","No","Yes","Yes","Yes","Yes","Yes","No"],
})
print(df)

# ---- Manual entropy / gini of target ----
p = df["Play"].value_counts(normalize=True)
print("\nEntropy(Play) =", round(-(p * np.log2(p)).sum(), 3))
print("Gini(Play)    =", round(1 - (p ** 2).sum(), 3))

# Information gain of each feature
def entropy(s):
    p = s.value_counts(normalize=True)
    return -(p * np.log2(p)).sum()
base = entropy(df["Play"])
gains = {}
for col in ["Outlook", "Temp", "Humidity", "Wind"]:
    w = sum(len(g) / len(df) * entropy(g["Play"]) for _, g in df.groupby(col))
    gains[col] = base - w
print("Information Gain:", {k: round(v, 3) for k, v in gains.items()})

# ---- sklearn needs numbers -> one-hot encode ----
X = pd.get_dummies(df.drop(columns="Play"), dtype=int)
y = df["Play"]
tree = DecisionTreeClassifier(criterion="entropy", random_state=0).fit(X, y)
print("\n", export_text(tree, feature_names=list(X.columns)))

new_day = pd.DataFrame([{"Outlook": "Sunny", "Temp": "Cool", "Humidity": "Normal", "Wind": "Strong"}])
new_X = pd.get_dummies(new_day).reindex(columns=X.columns, fill_value=0)
print("Prediction for new day:", tree.predict(new_X)[0])

# ---- Visualization ----
fig, ax = plt.subplots(1, 3, figsize=(22, 6), gridspec_kw={"width_ratios": [1, 1, 2.2]})
sns.countplot(data=df, x="Outlook", hue="Play", palette="Set2", ax=ax[0])
ax[0].set_title("Play vs Outlook")
sns.barplot(x=list(gains.keys()), y=list(gains.values()), hue=list(gains.keys()),
            palette="coolwarm", legend=False, ax=ax[1])
ax[1].set_title("Information Gain of each feature")
plot_tree(tree, feature_names=X.columns, class_names=tree.classes_, filled=True,
          rounded=True, fontsize=9, ax=ax[2])
ax[2].set_title("Decision Tree (entropy)")
plt.tight_layout()
plt.savefig("plots/05_decision_tree_1.png", dpi=100)
plt.show()
