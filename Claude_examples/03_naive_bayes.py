"""
3. NAIVE BAYES IMPLEMENTATION
(a) GaussianNB  -> numeric features (Iris)
(b) MultinomialNB -> text data (spam / ham)
"""
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB, MultinomialNB
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# ---------- (a) Gaussian Naive Bayes ----------
iris = load_iris()
X = iris.data[:, 2:4]            # petal length & petal width (2D -> easy to plot)
y = iris.target
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=1)

gnb = GaussianNB().fit(X_train, y_train)
y_pred = gnb.predict(X_test)
print("GaussianNB accuracy:", round(accuracy_score(y_test, y_pred), 3))
print(classification_report(y_test, y_pred, target_names=iris.target_names))
print("Class priors:", gnb.class_prior_)
print("Prob. of first test sample:", gnb.predict_proba(X_test[:1]).round(3))

# ---------- (b) Multinomial Naive Bayes (text) ----------
texts = ["win money now", "free lottery prize", "claim your free prize now",
         "cheap loans win cash", "meeting at 10 am", "lunch with team tomorrow",
         "project report attached", "see you at the meeting", "free cash offer",
         "please review the report"]
labels = ["spam", "spam", "spam", "spam", "ham", "ham", "ham", "ham", "spam", "ham"]

vec = CountVectorizer()
X_text = vec.fit_transform(texts)
mnb = MultinomialNB().fit(X_text, labels)
new = ["free prize money", "team meeting report"]
print("\nText predictions:", dict(zip(new, mnb.predict(vec.transform(new)))))

# ---------- Visualization ----------
fig, ax = plt.subplots(1, 3, figsize=(18, 5))

# decision boundary
xx, yy = np.meshgrid(np.linspace(0, 7.5, 300), np.linspace(0, 3, 300))
Z = gnb.predict(np.c_[xx.ravel(), yy.ravel()]).reshape(xx.shape)
ax[0].contourf(xx, yy, Z, alpha=0.3, cmap="viridis")
sns.scatterplot(x=X[:, 0], y=X[:, 1], hue=iris.target_names[y], palette="viridis",
                edgecolor="k", ax=ax[0])
ax[0].set(xlabel="Petal length", ylabel="Petal width", title="GaussianNB decision regions")

sns.heatmap(confusion_matrix(y_test, y_pred), annot=True, cmap="Blues", ax=ax[1],
            xticklabels=iris.target_names, yticklabels=iris.target_names)
ax[1].set(title="GaussianNB Confusion Matrix", xlabel="Predicted", ylabel="Actual")

# word log-probabilities per class
wp = pd.DataFrame(np.exp(mnb.feature_log_prob_), index=mnb.classes_,
                  columns=vec.get_feature_names_out())
sns.heatmap(wp, cmap="magma", ax=ax[2])
ax[2].set_title("MultinomialNB: P(word | class)")
plt.tight_layout()
plt.savefig("plots/03_naive_bayes.png", dpi=100)
plt.show()
