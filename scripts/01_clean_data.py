"""
01_clean_data.py
Clean and standardize CiteSpace keyword data and NVivo thematic codes.
"""

import pandas as pd
import os

os.makedirs("outputs", exist_ok=True)

# ---- Load CiteSpace keyword data ----
keywords = pd.read_csv("data/keywords_citespace.csv")
keywords["keyword"] = keywords["keyword"].str.strip()

print(f"CiteSpace keywords: {len(keywords)} entries")
print(f"  Year range: {keywords['first_year'].min()} - {keywords['first_year'].max()}")
print(f"  Total frequency: {keywords['frequency'].sum()}")

# ---- Load CiteSpace cluster data ----
clusters = pd.read_csv("data/keyword_clusters.csv")
clusters["cluster_label"] = clusters["cluster_label"].str.strip()

print(f"\nCiteSpace clusters: {len(clusters)} clusters")
print(f"  Mean silhouette: {clusters['silhouette'].mean():.3f}")

# ---- Load NVivo thematic codes ----
themes = pd.read_csv("data/thematic_codes_nvivo.csv")
for col in ["level1", "level2", "level3"]:
    themes[col] = themes[col].str.strip()

print(f"\nNVivo codes: {len(themes)} nodes")
print(f"  Level-1 categories: {themes['level1'].nunique()}")
print(f"  Level-2 categories: {themes['level2'].nunique()}")
print(f"  Total references: {themes['reference_count'].sum()}")

# ---- Save cleaned versions ----
keywords.to_csv("outputs/cleaned_keywords.csv", index=False)
clusters.to_csv("outputs/cleaned_clusters.csv", index=False)
themes.to_csv("outputs/cleaned_themes.csv", index=False)

print("\nCleaned data saved to outputs/")
