import pandas as pd
from sklearn.cluster import KMeans
data = pd.read_csv("assignment 15.csv")
X = data[["Income", "Spending"]]
kmeans = KMeans(n_clusters=3)
kmeans.fit(X)
data["Cluster"] = kmeans.labels_
print(data)
