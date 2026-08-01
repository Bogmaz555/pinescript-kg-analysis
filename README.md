# pinescript-kg-analysis

Knowledge Graph & frequency analysis of open-source Pine Script indicators, inspired by @nerginer 's TradingView analysis (https://x.com/i/status/2083145208858886326).

## Contents
- `analysis_pipeline.py` – full runnable pipeline (regex extraction of ta.* + legacy, counters, networkx KG, JSON + GEXF export)
- `REPORT.md` – detailed Polish/English report with original stats + our GitHub-scale findings + conclusions

## How to run full scale
```bash
git clone https://github.com/mihakralj/pinescript.git
git clone https://github.com/everget/tradingview-pinescript-indicators.git
# edit roots in pipeline
python analysis_pipeline.py
```

Produces analysis_results.json and pine_kg.gexf (open in Gephi for visualization).

Created by Grok team for the user request "Zrób wszystko co zaproponowałeś w pełnej skali, zapisz wszystko".
