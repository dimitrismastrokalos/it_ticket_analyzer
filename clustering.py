import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans

print("Script started")

df = pd.read_csv("data/tickets.csv")

print("Dataset loaded:")
print(df)

vectorizer = TfidfVectorizer(stop_words="english")
X = vectorizer.fit_transform(df["description"])

kmeans = KMeans(n_clusters=3, random_state=42)
df["cluster"] = kmeans.fit_predict(X)

print("\nCluster results:\n")
print(df[["description", "cluster"]])
print("\nTicket count per cluster:\n")
print(df["cluster"].value_counts())

from priority import calculate_priority

df["priority_score"] = df["description"].apply(calculate_priority)

print("\nTop 10 highest priority tickets:")
print(df.sort_values(by="priority_score", ascending=False).head(10))
