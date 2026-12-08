"""
10. APRIORI - IMPLEMENTATION 2 (from scratch in pure Python + pandas)
Shows the algorithm: generate candidates -> count support -> prune -> repeat
"""
from itertools import combinations
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns

transactions = [
    {"Pen", "Notebook", "Eraser"},
    {"Pen", "Notebook"},
    {"Pen", "Pencil", "Eraser"},
    {"Notebook", "Pencil"},
    {"Pen", "Notebook", "Pencil", "Eraser"},
    {"Pen", "Eraser"},
    {"Notebook", "Eraser"},
    {"Pen", "Notebook", "Eraser"},
]
MIN_SUPPORT = 0.375      # itemset must appear in >= 3 of 8 transactions
MIN_CONF = 0.7
N = len(transactions)

def support(itemset):
    return sum(itemset <= t for t in transactions) / N

# ---- Level-wise search ----
items = sorted({i for t in transactions for i in t})
L = [frozenset([i]) for i in items if support({i}) >= MIN_SUPPORT]   # L1
all_frequent = {s: support(s) for s in L}
k = 2
while L:
    # join step: combine frequent (k-1)-itemsets
    candidates = {a | b for a in L for b in L if len(a | b) == k}
    # prune step: every (k-1) subset must be frequent (Apriori property)
    candidates = [c for c in candidates
                  if all(frozenset(s) in all_frequent for s in combinations(c, k - 1))]
    L = [c for c in candidates if support(c) >= MIN_SUPPORT]
    print(f"Level {k}: {len(candidates)} candidates -> {len(L)} frequent")
    all_frequent.update({c: support(c) for c in L})
    k += 1

freq_df = pd.DataFrame([(", ".join(sorted(s)), len(s), sup) for s, sup in all_frequent.items()],
                       columns=["itemset", "size", "support"]).sort_values("support", ascending=False)
print("\nFrequent itemsets:\n", freq_df)

# ---- Rule generation ----
rules = []
for itemset, sup in all_frequent.items():
    if len(itemset) < 2:
        continue
    for r in range(1, len(itemset)):
        for A in map(frozenset, combinations(itemset, r)):
            B = itemset - A
            conf = sup / all_frequent[A]
            lift = conf / all_frequent[B]
            if conf >= MIN_CONF:
                rules.append([", ".join(sorted(A)), ", ".join(sorted(B)), sup, conf, lift])
rules_df = pd.DataFrame(rules, columns=["antecedent", "consequent", "support", "confidence", "lift"]).round(3)
print("\nAssociation rules:\n", rules_df.round(3))

# ---- Visualization ----
fig, ax = plt.subplots(1, 3, figsize=(20, 6))
onehot = pd.DataFrame([{i: int(i in t) for i in items} for t in transactions],
                      index=[f"T{i+1}" for i in range(N)])
sns.heatmap(onehot, annot=True, cbar=False, cmap="Greens", linewidths=0.5, ax=ax[0])
ax[0].set_title("Transaction matrix")

sns.barplot(data=freq_df, x="support", y="itemset", hue="size", dodge=False, palette="mako", ax=ax[1])
ax[1].axvline(MIN_SUPPORT, color="red", ls="--", label="min_support")
ax[1].set_title("Frequent itemsets")

rules_df["rule"] = rules_df["antecedent"] + "  ->  " + rules_df["consequent"]
sns.barplot(data=rules_df, x="confidence", y="rule", hue="lift", palette="flare", dodge=False, ax=ax[2])
ax[2].axvline(MIN_CONF, color="red", ls="--")
ax[2].set_xlim(0, 1)
ax[2].set_title("Association rules: confidence (colour = lift)")
plt.tight_layout()
plt.savefig("plots/10_apriori_2.png", dpi=100)
plt.show()
