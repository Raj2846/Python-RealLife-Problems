"""
8. AGGLOMERATIVE CLUSTERING - 2
Compare linkage methods (ward, complete, average, single) on different shapes,
choose number of clusters with silhouette score.
"""
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import make_blobs, make_moons
from sklearn.cluster import AgglomerativeClustering
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

blobs, _ = make_blobs(n_samples=300, centers=3, cluster_std=1.0, random_state=7)
moons, _ = make_moons(n_samples=300, noise=0.05, random_state=7)
datasets = {"Blobs": StandardScaler().fit_transform(blobs),
            "Moons": StandardScaler().fit_transform(moons)}
n_clusters = {"Blobs": 3, "Moons": 2}
linkages = ["ward", "complete", "average", "single"]

fig, ax = plt.subplots(2, 4, figsize=(20, 9))
for i, (name, X) in enumerate(datasets.items()):
    for j, link in enumerate(linkages):
        labels = AgglomerativeClustering(n_clusters=n_clusters[name], linkage=link).fit_predict(X)
        s = silhouette_score(X, labels)
        sns.scatterplot(x=X[:, 0], y=X[:, 1], hue=labels, palette="Set1", s=20,
                        legend=False, ax=ax[i, j])
        ax[i, j].set_title(f"{name} | {link} | silhouette={s:.2f}")
        print(f"{name:6s} {link:9s} silhouette = {s:.3f}")
plt.tight_layout()
plt.savefig("plots/08_agglomerative_linkages.png", dpi=100)

# ---- Choosing k with silhouette score + distance threshold ----
X = datasets["Blobs"]
ks = range(2, 9)
sil = [silhouette_score(X, AgglomerativeClustering(n_clusters=k).fit_predict(X)) for k in ks]
print("\nBest k by silhouette:", list(ks)[int(np.argmax(sil))])

# distance_threshold lets the algorithm decide number of clusters
auto = AgglomerativeClustering(n_clusters=None, distance_threshold=10).fit(X)
print("Clusters found with distance_threshold=10:", auto.n_clusters_)

fig, ax = plt.subplots(1, 2, figsize=(13, 5))
sns.lineplot(x=list(ks), y=sil, marker="o", ax=ax[0])
ax[0].set(xlabel="k (n_clusters)", ylabel="Silhouette score", title="Choosing k")
sns.scatterplot(x=X[:, 0], y=X[:, 1], hue=auto.labels_, palette="Set2", ax=ax[1])
ax[1].set_title(f"distance_threshold=10 -> {auto.n_clusters_} clusters")
plt.tight_layout()
plt.savefig("plots/08_agglomerative_choose_k.png", dpi=100)
plt.show()
