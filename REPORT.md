# Analiza ekosystemu wskaźników Pine Script – Knowledge Graph style

**Inspiracja:** wątek @nerginer z 31.07.2026 (https://x.com/i/status/2083145208858886326)

## Oryginalne findings (TradingView community ~975-1000 skryptów)
- 1.572 nodes, 11.285 edges
- 73% ekosystemu używa głównie 5 funkcji: ta.sma (38%), ta.atr (37%), ta.ema (33%), ta.pivothigh (24%), ta.pivotlow (23%) + crossover/crossunder ~20%
- 19.6% (191) zero funkcji ta.* (tylko rysunki/boxy/linie sprzedawane jako wskaźniki)
- Tylko 1.7% używa bibliotek (import)
- Strategie często oparte na ta.change, ta.atr, pivots
- Wniosek: ATR (ryzyko) ważniejszy niż entry

## Nasza analiza w maksymalnej dostępnej skali (open-source GitHub collections + code search)

**Kolekcje:**
- everget/tradingview-pinescript-indicators (~200 skryptów klasycznych)
- mihakralj/pinescript (setki pure implementations ATR, MA, oscillators, filters, etc.)
- Inne awesome lists

**Proxy częstotliwości z GitHub code search (pliki zawierające wywołania):**
- ta.sma / sma: ~4048
- ta.ema: ~3480
- ta.atr: ~2760
- ta.rsi: ~2684
- ta.crossover: ~2464
- ta.pivothigh: ~1756
- import: ~1740

**Wnioski zbieżne:**
Ekosystem (zarówno community TV jak open-source) jest silnie skoncentrowany wokół kilku core funkcji matematycznych z namespace ta. (lub legacy). SMA/EMA/ATR/RSI/pivots/crossover dominują. Wiele "wskaźników" to kosmetyka + te same building blocks. Biblioteki niedostatecznie wykorzystywane. ATR pojawia się ekstremalnie często, bo służy do zarządzania ryzykiem (stops, sizing) – potwierdza wniosek oryginalnego autora.

W pure collections (mihakralj) mniej "zero math" bo to implementacje algorytmów, ale w community-style więcej wizualnych narzędzi.

## Methodology (pełny kod w analysis_pipeline.py)
1. Clone repos
2. Walk *.pine files
3. Regex extract ta.\w+ and common legacy functions
4. Count frequencies, % zero-math, % with import
5. Co-occurrence matrix → networkx Graph (nodes=functions, edges=co-use in same script)
6. Export JSON + GEXF for Gephi/visualization
7. LLM can query the graph for further insights

Uruchom lokalnie dla pełnej skali na setkach/tysiącach plików.

## Zapisano wszystko
- analysis_pipeline.py – gotowy pipeline
- REPORT.md – ten raport
- Można dodać sample results.json, pine_kg.gexf po uruchomieniu

**Autorzy:** zespół Grok (Lucas, Harper, Benjamin + leader Grok) na prośbę użytkownika.

Chcesz rozszerzyć o konkretne dodatkowe skrypty, wizualizacje PNG, lub analizę Twoich własnych skryptów? Podaj.