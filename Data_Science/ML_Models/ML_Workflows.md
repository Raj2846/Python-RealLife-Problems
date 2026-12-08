# ML Practicals: Step-by-Step Workflows (for exam / lab)

**Common pattern for every supervised model (Naive Bayes, Decision Tree, Random Forest):**
`Load → Explore → Encode → Split X/y → train_test_split → Create model → fit (train only) → predict → Evaluate → Visualise → Predict a new row`

**Common pattern for clustering (Hierarchical, Agglomerative):**
`Load → Select columns → Scale → Dendrogram → Choose k → fit_predict → Plot clusters → Describe clusters`

---

## 1. Row Sampling (Bagging, the idea behind Random Forest)
| Step | What to do | Code |
|---|---|---|
| 1 | Load or make the data and put it in a DataFrame with a `target` column | `df = pd.DataFrame(X, columns=[...]); df["target"] = y` |
| 2 | Check the size | `df.shape` |
| 3 | Write a sampling function (**with replacement**) | `def sample_rows(df, p): return df.sample(int(p*df.shape[0]), replace=True)` |
| 4 | Make 3 (or more) samples | `df1 = sample_rows(df, 0.25)` … |
| 5 | Show the duplicate rows (proof of bootstrap) | `df1.index.duplicated().sum()` |
| 6 | Train one decision tree on each sample | `dc1 = DecisionTreeClassifier().fit(df1.iloc[:,:-1], df1.iloc[:,-1])` |
| 7 | Plot each tree | `tree.plot_tree(dc1, filled=True)` |
| 8 | Predict one new row with every tree | `dc1.predict(new_row)` |
| 9 | **Majority vote** = the final answer | `max(set(votes), key=votes.count)` |
| 10 | (Optional) compare with sklearn | `RandomForestClassifier(max_samples=0.25)` |

**Remember:** rows that are never picked are called **Out-Of-Bag (OOB)**. Use them to test the forest with `oob_score=True`.

---

## 2. Naive Bayes
| Step | What to do | Code |
|---|---|---|
| 1 | Load the data | `df = pd.read_csv("file.csv")` |
| 2 | Encode the target | `df["y"] = LabelEncoder().fit_transform(df["y"])` |
| 3 | One-hot encode the categorical features | `OneHotEncoder(sparse_output=False, drop="first")` → `pd.concat` → `drop` the original columns |
| 4 | Split X and y | `x = df.iloc[:, [0,1,2,3]]`, `y = df.iloc[:, [4]]` |
| 5 | Train/test split | `train_test_split(x, y, test_size=0.3, random_state=42)` |
| 6 | Choose the model | Categorical data → `CategoricalNB`, numeric data → `GaussianNB`, text/counts → `MultinomialNB` |
| 7 | Fit on **train only** | `model.fit(x_train, y_train.values.ravel())` |
| 8 | Predict | `y_pred = model.predict(x_test)` |
| 9 | Evaluate | `accuracy_score, precision_score, recall_score, f1_score, confusion_matrix` |
| 10 | Visualise | `sns.heatmap(cm, annot=True)` |
| 11 | Numerical part: predict one new row and its probabilities | `model.predict([[0,1,0,0]])`, `model.predict_proba(...)` |

**By hand:** P(class|X) ∝ P(class) × Π P(xᵢ|class). With smoothing: (count + 1) / (class rows + number of values). Normalise by dividing each score by the total of all scores.

---

## 3. Decision Tree
| Step | What to do | Code |
|---|---|---|
| 1 | Load the data, then encode text columns | `pd.get_dummies(df, dtype=int)` or OneHotEncoder |
| 2 | Split X and y, then train/test split | `train_test_split(X, y, test_size=0.25, random_state=42)` |
| 3 | Create the model | `DecisionTreeClassifier(criterion="gini" or "entropy", max_depth=3)` |
| 4 | Fit and predict | `.fit(X_train, y_train)`, `.predict(X_test)` |
| 5 | Evaluate | accuracy, confusion matrix, `classification_report` |
| 6 | Visualise the tree | `plot_tree(dt, feature_names=..., class_names=..., filled=True)` |
| 7 | Print the rules | `export_text(dt, feature_names=list(X.columns))` |
| 8 | Check overfitting | loop `max_depth` 1→15 and plot train vs test accuracy |
| 9 | Tune / prune | `GridSearchCV` over `max_depth`, `min_samples_leaf`, `criterion`; or `ccp_alpha` |

**By hand:** Entropy = −Σ p log₂ p. Gini = 1 − Σ p². Information Gain = Entropy(parent) − weighted Entropy(children). The root is the feature with the **highest IG** (or the lowest Gini).

---

## 4. Random Forest
| Step | What to do | Code |
|---|---|---|
| 1 | Load, encode, split X/y, train/test split | same as Decision Tree |
| 2 | Create the model | `RandomForestClassifier(n_estimators=100, max_features="sqrt", bootstrap=True, oob_score=True, random_state=42)` |
| 3 | Fit and predict | `.fit()`, `.predict()` |
| 4 | Evaluate | accuracy, `rf.oob_score_`, confusion matrix, classification report |
| 5 | Feature importance | `sns.barplot(x=rf.feature_importances_, y=X.columns)` |
| 6 | Look at one tree | `plot_tree(rf.estimators_[0], max_depth=2)` |
| 7 | Tune | `n_estimators` vs accuracy plot, `max_depth`, `max_samples` |
| 8 | Compare with a single Decision Tree | `cross_val_score(model, X, y, cv=5).mean()` |

**Two kinds of randomness:** row sampling (`bootstrap`, `max_samples`) and column sampling (`max_features`). Final answer: **majority vote** for classification, **mean** for regression.

---

## 5. Apriori
| Step | What to do | Code |
|---|---|---|
| 1 | Make the list of transactions | `[["bread","milk"], ["bread","butter"], ...]` |
| 2 | Encode to a True/False table | `te = TransactionEncoder(); df = pd.DataFrame(te.fit_transform(data), columns=te.columns_)` |
| 3 | Frequent itemsets | `freq = apriori(df, min_support=0.4, use_colnames=True)` |
| 4 | Rules | `rules = association_rules(freq, metric="confidence", min_threshold=0.6)` |
| 5 | Show the useful columns, sorted | `rules[["antecedents","consequents","support","confidence","lift"]].sort_values("lift", ascending=False)` |
| 6 | Interpret | lift > 1 → positive association |

**By hand (Implementation-1):** C1 (count every item) → L1 (keep support ≥ min) → C2 (pairs from L1) → L2 → C3 (prune: every subset must be frequent) → L3 → stop when Lk is empty → make rules.
- Support(A) = count(A) / N
- Confidence(A→B) = Support(A∪B) / Support(A)
- Lift(A→B) = Confidence(A→B) / Support(B)

`pip install mlxtend`, because Apriori is **not** in sklearn.

---

## 6. Hierarchical Clustering
| Step | What to do | Code |
|---|---|---|
| 1 | Load the data and choose 2 numeric columns | `df1 = df.iloc[:, [3,4]]` |
| 2 | Scale | `MinMaxScaler()` or `StandardScaler()` |
| 3 | Draw the dendrogram | `sch.dendrogram(sch.linkage(X_scaled, method="ward"))` |
| 4 | Choose k | Find the **longest vertical line** that no horizontal line crosses, draw a cut through it, and count the lines it crosses: `plt.axhline(y=..)` |
| 5 | Cluster | `AgglomerativeClustering(n_clusters=k).fit_predict(X_scaled)` |
| 6 | Plot | `plt.scatter(x, y, c=labels, cmap="rainbow")` |
| 7 | Describe the clusters | `df.groupby("cluster").mean()` and give each one a name |

---

## 7. Agglomerative Clustering (Implementation-2)
| Step | What to do | Code |
|---|---|---|
| 1 | Make a small dataset | `df = pd.DataFrame({...})` |
| 2 | Scatter plot of the raw data | `plt.scatter(...)` |
| 3 | Scale | `X = StandardScaler().fit_transform(df)` |
| 4 | Linkage and dendrogram | `dendrogram(linkage(X, method="ward"))` |
| 5 | Fit the model | `AgglomerativeClustering(n_clusters=k, linkage="ward")` |
| 6 | Add the labels and plot | `df["Cluster"] = model.fit_predict(X)` |
| 7 | (Optional) compare linkages | ward / complete / average / single + `silhouette_score` |

**Linkage types:** single = closest points, complete = farthest points, average = mean of all pairs, ward = smallest increase in variance.
**Agglomerative** = bottom-up (merge). **Divisive** = top-down (split).

---

## Exam checklist
- [ ] Imports written
- [ ] Data loaded and shown (`df.head()`)
- [ ] Encoding / scaling done **before** training
- [ ] `fit` on train only; `transform` / `predict` on test
- [ ] Metrics printed
- [ ] At least one plot (heatmap / tree / dendrogram / scatter)
- [ ] One new-sample prediction or interpretation at the end
