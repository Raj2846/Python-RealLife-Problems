"""
7. HIERARCHICAL CLUSTERING IMPLEMENTATION
scipy linkage + dendrogram, cutting the tree, sklearn AgglomerativeClustering, seaborn clustermap
"""
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.cluster.hierarchy import linkage, dendrogram, fcluster
from sklearn.cluster import AgglomerativeClustering
from sklearn.preprocessing import StandardScaler

# ---- Sample data: customers ----
df = pd.DataFrame({
    "Customer": [f"C{i}" for i in range(1, 16)],
    "Annual_Income": [15, 16, 17, 18, 19, 55, 57, 58, 60, 62, 95, 98, 100, 103, 110],
    "Spending_Score": [39, 81, 6, 77, 40, 50, 46, 55, 52, 48, 15, 90, 20, 85, 10],
}).set_index("Customer")
print(df)
X = StandardScaler().fit_transform(df)

# ---- Step 1: build hierarchy (Ward linkage) ----
Z = linkage(X, method="ward")
print("\nLinkage matrix [cluster1, cluster2, distance, size]:\n", Z.round(2))

# ---- Step 2: cut the dendrogram into k clusters ----
df["Cluster_scipy"] = fcluster(Z, t=4, criterion="maxclust")

# ---- Same thing with sklearn ----
hc = AgglomerativeClustering(n_clusters=4, linkage="ward")
df["Cluster_sklearn"] = hc.fit_predict(X)
print(df)

# ---- Visualization ----
fig, ax = plt.subplots(1, 2, figsize=(16, 6))
dendrogram(Z, labels=df.index.tolist(), color_threshold=1.5, ax=ax[0])
ax[0].axhline(1.5, color="red", ls="--", label="cut -> 4 clusters")
ax[0].set(title="Dendrogram (Ward)", ylabel="Distance")
ax[0].legend()

sns.scatterplot(data=df, x="Annual_Income", y="Spending_Score", hue="Cluster_sklearn",
                palette="Set1", s=120, ax=ax[1])
for name, r in df.iterrows():
    ax[1].text(r.Annual_Income + 1, r.Spending_Score + 1, name, fontsize=8)
ax[1].set_title("Hierarchical clusters (k=4)")
plt.tight_layout()
plt.savefig("plots/07_hierarchical_clustering.png", dpi=100)

# Seaborn clustermap = heatmap + dendrograms on rows/cols
g = sns.clustermap(df[["Annual_Income", "Spending_Score"]], method="ward",
                   standard_scale=1, cmap="viridis", figsize=(6, 8))
g.fig.suptitle("Seaborn clustermap", y=1.02)
g.savefig("plots/07_clustermap.png", dpi=100)
plt.show()
