import pandas as pd
import matplotlib.pyplot as plt
from sklearn.decomposition import PCA

data = pd.read_csv("data.csv", index_col=0)
labels = pd.read_csv("labels.csv", index_col=0)

print(data.shape)
print(labels["Class"].value_counts())

points = PCA(n_components=2).fit_transform(data)

for cancer in labels["Class"].unique():
    mask = (labels["Class"] == cancer).to_numpy()
    plt.scatter(points[mask, 0], points[mask, 1], label=cancer, s=10)

plt.xlabel("PC1")
plt.ylabel("PC2")
plt.legend()
plt.savefig("pca.png")
plt.show()

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, ConfusionMatrixDisplay

y = labels.loc[data.index, "Class"]

X_train, X_test, y_train, y_test = train_test_split(
    data, y, test_size=0.2, random_state=42, stratify=y
)

model = LogisticRegression(max_iter=5000)
model.fit(X_train, y_train)
print("Train accuracy:", model.score(X_train, y_train))
print("Test accuracy:", model.score(X_test, y_test))
predictions = model.predict(X_test)

print(classification_report(y_test, predictions))

ConfusionMatrixDisplay.from_predictions(y_test, predictions)
plt.savefig("confusion_matrix.png")
plt.show()