"""
9. APRIORI - IMPLEMENTATION 1 (using mlxtend library)
NOTE: sklearn does NOT have Apriori -> install:  pip install mlxtend
"""
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from mlxtend.preprocessing import TransactionEncoder
from mlxtend.frequent_patterns import apriori, association_rules

transactions = [
    ["Milk", "Bread", "Butter"],
    ["Bread", "Butter"],
    ["Milk", "Bread", "Eggs"],
    ["Milk", "Bread", "Butter", "Eggs"],
    ["Bread", "Eggs"],
    ["Milk", "Butter"],
    ["Milk", "Bread", "Butter"],
    ["Bread", "Jam"],
    ["Milk", "Bread", "Jam", "Butter"],
    ["Eggs", "Milk"],
]

# ---- Step 1: one-hot encode transactions ----
te = TransactionEncoder()
df = pd.DataFrame(te.fit(transactions).transform(transactions), columns=te.columns_)
print(df.astype(int))

# ---- Step 2: frequent itemsets ----
freq = apriori(df, min_support=0.3, use_colnames=True)
freq["length"] = freq["itemsets"].apply(len)
print("\nFrequent itemsets:\n", freq.sort_values("support", ascending=False))

# ---- Step 3: association rules ----
rules = association_rules(freq, metric="confidence", min_threshold=0.6)
rules = rules[["antecedents", "consequents", "support", "confidence", "lift"]]
print("\nRules:\n", rules.sort_values("lift", ascending=False).round(3))

# ---- Visualization ----
fig, ax = plt.subplots(1, 3, figsize=(20, 6))
item_sup = df.mean().sort_values(ascending=False)
sns.barplot(x=item_sup.index, y=item_sup.values, hue=item_sup.index, palette="Blues_r",
            legend=False, ax=ax[0])
ax[0].set(title="Support of single items", ylabel="Support")

top = freq.sort_values("support", ascending=False).copy()
top["itemsets"] = top["itemsets"].apply(lambda s: ", ".join(sorted(s)))
sns.barplot(data=top, x="support", y="itemsets", hue="length", dodge=False, palette="viridis", ax=ax[1])
ax[1].set_title("Frequent itemsets (min_support=0.3)")

r = rules.copy()
r["antecedents"] = r["antecedents"].apply(lambda s: ", ".join(s))
r["consequents"] = r["consequents"].apply(lambda s: ", ".join(s))
pivot = r.pivot_table(index="antecedents", columns="consequents", values="lift")
sns.heatmap(pivot, annot=True, cmap="YlGnBu", ax=ax[2])
ax[2].set_title("Rule lift: antecedent -> consequent")
plt.tight_layout()
plt.savefig("plots/09_apriori_1.png", dpi=100)
plt.show()
