# Imports Cheat Sheet: ML Practicals (for revision)

## Install once
```bash
pip install numpy pandas matplotlib seaborn scikit-learn scipy mlxtend
```

---

## 1. All-in-one import block (runs every topic)
```python
# Basic libraries
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from itertools import combinations                      # Apriori from scratch

# Datasets (sample data)
from sklearn.datasets import (load_iris, load_breast_cancer,
                              make_classification, make_moons, make_blobs)

# Splitting & tuning
from sklearn.model_selection import train_test_split, cross_val_score, GridSearchCV

# Preprocessing
from sklearn.preprocessing import StandardScaler
from sklearn.feature_extraction.text import CountVectorizer

# Models: classification
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import GaussianNB, MultinomialNB
from sklearn.tree import DecisionTreeClassifier, plot_tree, export_text
from sklearn.ensemble import RandomForestClassifier

# Models: clustering
from sklearn.cluster import AgglomerativeClustering
from scipy.cluster.hierarchy import linkage, dendrogram, fcluster

# Metrics
from sklearn.metrics import (accuracy_score, precision_score, recall_score, f1_score,
                             confusion_matrix, classification_report,
                             roc_curve, roc_auc_score, precision_recall_curve,
                             silhouette_score)

# Apriori (NOT in sklearn -> mlxtend)
from mlxtend.preprocessing import TransactionEncoder
from mlxtend.frequent_patterns import apriori, association_rules
```

---

## 2. Imports by topic
Every topic also needs the basics: `numpy`, `pandas`, `matplotlib.pyplot`, `seaborn`.

| Topic | Extra imports |
|---|---|
| **Classification metrics** | `make_classification`, `train_test_split`, `LogisticRegression`, `accuracy_score`, `precision_score`, `recall_score`, `f1_score`, `confusion_matrix`, `classification_report`, `roc_curve`, `roc_auc_score`, `precision_recall_curve` |
| **Row sampling in Random Forest** | `load_iris`, `RandomForestClassifier`, `cross_val_score` |
| **Naive Bayes** | `load_iris`, `train_test_split`, `GaussianNB`, `MultinomialNB`, `CountVectorizer`, `accuracy_score`, `confusion_matrix`, `classification_report` |
| **Random Forest classifier** | `load_breast_cancer`, `train_test_split`, `RandomForestClassifier`, `plot_tree`, `accuracy_score`, `confusion_matrix`, `classification_report` |
| **Decision Tree 1** | `DecisionTreeClassifier`, `plot_tree`, `export_text` |
| **Decision Tree 2** | `make_moons`, `train_test_split`, `GridSearchCV`, `DecisionTreeClassifier`, `accuracy_score` |
| **Hierarchical clustering** | `linkage`, `dendrogram`, `fcluster` (scipy), `AgglomerativeClustering`, `StandardScaler` |
| **Agglomerative 2** | `make_blobs`, `make_moons`, `AgglomerativeClustering`, `silhouette_score`, `StandardScaler` |
| **Apriori 1 (library)** | `TransactionEncoder`, `apriori`, `association_rules` (all from mlxtend) |
| **Apriori 2 (from scratch)** | `from itertools import combinations` |

---

## 3. What each import does (quick memory list)

| Import | Module | Used for |
|---|---|---|
| `train_test_split` | sklearn.model_selection | Split data into train and test sets |
| `cross_val_score` | sklearn.model_selection | k-fold cross-validation accuracy |
| `GridSearchCV` | sklearn.model_selection | Try every combination of hyper-parameters |
| `StandardScaler` | sklearn.preprocessing | Scale features to mean 0, std 1 (needed for clustering) |
| `CountVectorizer` | sklearn.feature_extraction.text | Turn text into word-count vectors |
| `LogisticRegression` | sklearn.linear_model | Simple classifier (used for the metrics demo) |
| `GaussianNB` | sklearn.naive_bayes | Naive Bayes for numeric (continuous) features |
| `MultinomialNB` | sklearn.naive_bayes | Naive Bayes for counts / text |
| `DecisionTreeClassifier` | sklearn.tree | Decision tree (`criterion="gini"` or `"entropy"`) |
| `plot_tree` | sklearn.tree | Draw the tree with matplotlib |
| `export_text` | sklearn.tree | Print the tree as if/else text rules |
| `RandomForestClassifier` | sklearn.ensemble | Many trees (`bootstrap`, `max_samples`, `oob_score`) |
| `AgglomerativeClustering` | sklearn.cluster | Bottom-up hierarchical clustering |
| `linkage` | scipy.cluster.hierarchy | Build the merge hierarchy (ward/single/complete/average) |
| `dendrogram` | scipy.cluster.hierarchy | Plot the tree of merges |
| `fcluster` | scipy.cluster.hierarchy | Cut the dendrogram into k clusters |
| `accuracy_score` | sklearn.metrics | (TP+TN) / total |
| `precision_score` | sklearn.metrics | TP / (TP+FP) |
| `recall_score` | sklearn.metrics | TP / (TP+FN) |
| `f1_score` | sklearn.metrics | 2·P·R / (P+R) |
| `confusion_matrix` | sklearn.metrics | TN, FP, FN, TP table |
| `classification_report` | sklearn.metrics | Precision/recall/F1 per class |
| `roc_curve`, `roc_auc_score` | sklearn.metrics | ROC curve and area under it |
| `precision_recall_curve` | sklearn.metrics | Precision vs recall at each threshold |
| `silhouette_score` | sklearn.metrics | Cluster quality (-1 to 1, higher is better) |
| `TransactionEncoder` | mlxtend.preprocessing | Shopping lists -> True/False table |
| `apriori` | mlxtend.frequent_patterns | Find frequent itemsets (`min_support`) |
| `association_rules` | mlxtend.frequent_patterns | Rules with support, confidence, lift |
| `combinations` | itertools | Make item subsets (Apriori from scratch) |
| `load_iris`, `load_breast_cancer` | sklearn.datasets | Built-in real datasets |
| `make_classification`, `make_moons`, `make_blobs` | sklearn.datasets | Generate synthetic sample data |

---

## Exam tips
- **Apriori is not in sklearn.** It comes from `mlxtend`.
- **Dendrograms come from scipy** (`scipy.cluster.hierarchy`), not sklearn.
- `plot_tree` and `export_text` live in `sklearn.tree`.
- Naive Bayes classes live in `sklearn.naive_bayes`. Random Forest lives in `sklearn.ensemble`.
