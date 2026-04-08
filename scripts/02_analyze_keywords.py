"""
02_analyze_keywords.py
Analyze keyword centrality distribution and cluster structure.
Identify high-centrality bridge concepts and temporal patterns.
"""

import pandas as pd

# ---- Load cleaned data ----
keywords = pd.read_csv("outputs/cleaned_keywords.csv")
clusters = pd.read_csv("outputs/cleaned_clusters.csv")

# ---- Centrality analysis ----
# High betweenness centrality (>= 0.1) indicates bridge concepts
# that connect different discourse communities
high_centrality = keywords[keywords["betweenness_centrality"] >= 0.1].copy()
high_centrality = high_centrality.sort_values("betweenness_centrality", ascending=False)

print("=== High-centrality bridge concepts (>= 0.1) ===")
print(high_centrality[["keyword", "frequency", "betweenness_centrality", "first_year"]].to_string(index=False))

# ---- Temporal distribution ----
# Group keywords by first appearance year
yearly = keywords.groupby("first_year").agg(
    keyword_count=("keyword", "count"),
    total_frequency=("frequency", "sum"),
    mean_centrality=("betweenness_centrality", "mean")
).reset_index()

print("\n=== Keyword emergence by year ===")
print(yearly.to_string(index=False))

# ---- Cluster quality summary ----
print("\n=== Cluster summary ===")
cluster_summary = clusters[["cluster_label", "cluster_size", "silhouette", "mean_year"]].copy()
cluster_summary = cluster_summary.sort_values("cluster_size", ascending=False)
print(cluster_summary.to_string(index=False))

# ---- Save ----
high_centrality.to_csv("outputs/bridge_concepts.csv", index=False)
yearly.to_csv("outputs/temporal_distribution.csv", index=False)
cluster_summary.to_csv("outputs/cluster_summary.csv", index=False)

print("\nSaved to outputs/")
