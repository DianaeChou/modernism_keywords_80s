"""
03_build_knowledge_table.py
Cross-reference CiteSpace keyword metrics with NVivo thematic coding
to produce a structured knowledge table.
"""

import pandas as pd

# ---- Load data ----
keywords = pd.read_csv("outputs/cleaned_keywords.csv")
themes = pd.read_csv("outputs/cleaned_themes.csv")

# ---- Build mapping: keyword -> NVivo theme ----
# Match CiteSpace keywords to NVivo level-3 codes
# Some keywords map directly, others need manual alignment

keyword_to_theme = {}
for _, row in themes.iterrows():
    # Map the level-3 code name itself
    keyword_to_theme[row["level3"]] = {
        "level1": row["level1"],
        "level2": row["level2"],
        "nvivo_files": row["file_count"],
        "nvivo_references": row["reference_count"]
    }

# ---- Merge ----
records = []
for _, kw in keywords.iterrows():
    record = {
        "keyword": kw["keyword"],
        "first_year": kw["first_year"],
        "frequency": kw["frequency"],
        "betweenness_centrality": kw["betweenness_centrality"],
    }

    # Try to find matching NVivo theme
    theme = keyword_to_theme.get(kw["keyword"])
    if theme:
        record["nvivo_level1"] = theme["level1"]
        record["nvivo_level2"] = theme["level2"]
        record["nvivo_files"] = theme["nvivo_files"]
        record["nvivo_references"] = theme["nvivo_references"]
        record["cross_validated"] = True
    else:
        record["nvivo_level1"] = ""
        record["nvivo_level2"] = ""
        record["nvivo_files"] = ""
        record["nvivo_references"] = ""
        record["cross_validated"] = False

    records.append(record)

knowledge = pd.DataFrame(records)
knowledge = knowledge.sort_values("frequency", ascending=False)

# ---- Summary ----
matched = knowledge[knowledge["cross_validated"] == True]
unmatched = knowledge[knowledge["cross_validated"] == False]

print("=== Knowledge Table ===")
print(knowledge.to_string(index=False))
print(f"\nCross-validated: {len(matched)}/{len(knowledge)} keywords matched to NVivo codes")

if len(unmatched) > 0:
    print(f"\nUnmatched keywords (CiteSpace only):")
    for _, row in unmatched.iterrows():
        print(f"  - {row['keyword']} (freq={row['frequency']}, centrality={row['betweenness_centrality']})")

# ---- NVivo theme summary ----
theme_summary = themes.groupby(["level1", "level2"]).agg(
    node_count=("level3", "count"),
    total_files=("file_count", "sum"),
    total_references=("reference_count", "sum")
).reset_index()

print("\n=== NVivo Theme Structure ===")
print(theme_summary.to_string(index=False))

# ---- Save ----
knowledge.to_csv("outputs/knowledge_table.csv", index=False)
theme_summary.to_csv("outputs/theme_summary.csv", index=False)

print("\nSaved to outputs/")
