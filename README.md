# Modernism Keywords 80s

Computational structuring of Chinese modernist architectural theory discourse (1979–1989).

## Overview

This project extends a master's thesis that examines the formation of modernist architectural discourse in 1980s China from the perspective of intellectual history. The original study constructed a corpus of 147 relevant publications drawn from five major architectural journals published between 1979 and 1989, then used CiteSpace for bibliometric keyword analysis and NVivo for hierarchical thematic coding of 36 core texts. This repository provides a **reproducible Python pipeline** that cleans, analyzes, and cross-references outputs from both tools, producing structured knowledge representations of discourse evolution.

## Research Context

Chinese architectural discourse underwent rapid transformation during the reform era (1979–1989) as debates around modernism, tradition, national identity, and Western theoretical imports reshaped design theory. Drawing from *Jianzhu Xuebao* (Architectural Journal), *Jianzhushi* (The Architect), *Shijie Jianzhu* (World Architecture), *Xin Jianzhu* (New Architecture), and *Shidai Jianzhu* (Time + Architecture), this project computationally structures the keyword landscape of that period — identifying bridge concepts, discourse clusters, and thematic hierarchies.

## Data Sources

- **CiteSpace outputs**: 38 high-frequency keywords with first appearance year, frequency, and betweenness centrality; 10 keyword clusters (mean silhouette 0.955) derived from a co-occurrence network of 198 nodes and 418 links
- **NVivo outputs**: Three-level grounded-theory coding (selective → axial → open) with 54 open codes, 12 axial categories, and 3 selective categories, based on full-text coding of 36 core articles

## Project Structure

```
modernism_keywords_80s/
├── data/
│   ├── keywords_citespace.csv       # Keyword metrics (frequency, centrality, first year)
│   ├── keyword_clusters.csv         # Keyword clustering (10 clusters via LLR)
│   └── thematic_codes_nvivo.csv     # Three-level thematic coding (54 nodes)
├── scripts/
│   ├── 01_clean_data.py             # Data cleaning and standardization
│   ├── 02_analyze_keywords.py       # Centrality analysis and temporal patterns
│   └── 03_build_knowledge_table.py  # Cross-reference CiteSpace + NVivo
├── outputs/                         # Generated outputs
├── requirements.txt
└── README.md
```

## Usage

```bash
pip install -r requirements.txt

python scripts/01_clean_data.py
python scripts/02_analyze_keywords.py
python scripts/03_build_knowledge_table.py
```

## Key Outputs

| File | Description |
|------|-------------|
| `knowledge_table.csv` | Each CiteSpace keyword matched with NVivo thematic codes |
| `bridge_concepts.csv` | High betweenness-centrality keywords connecting discourse communities |
| `theme_summary.csv` | NVivo coding structure aggregated by theme level |
| `temporal_distribution.csv` | Keyword emergence patterns by year |
| `cluster_summary.csv` | CiteSpace cluster quality and composition |

## Methods

1. **Data Cleaning** — Standardize keyword entries from CiteSpace and NVivo exports.
2. **Keyword Analysis** — Identify bridge concepts via betweenness centrality (≥ 0.1); map temporal emergence patterns across 1978–1989.
3. **Cross-referencing** — Match CiteSpace keywords to NVivo three-level thematic codes, producing a unified knowledge table that links quantitative bibliometric measures with qualitative interpretive structure.

## Findings

The pipeline reveals that "现代建筑" (modern architecture) serves as the central hub of 1980s discourse (frequency 43, centrality 0.51), with 14 of 38 high-frequency keywords directly mappable to NVivo thematic codes. The three selective categories — 建筑创作 (architectural creation), 建筑实践 (architectural practice), 社会背景 (social context) — structure the full discourse landscape.

## Tools & Dependencies

- Python 3.8+
- pandas

## Related Work

Derived from a master's thesis at Harbin Institute of Technology (Shenzhen). Manuscript currently in submission.

## License

MIT
