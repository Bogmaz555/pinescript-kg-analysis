# Full Scale Pine Script Knowledge Graph & Frequency Analysis Pipeline
# Inspired by @nerginer (https://x.com/i/status/2083145208858886326)
# Run locally after cloning collections:
# git clone https://github.com/mihakralj/pinescript.git
# git clone https://github.com/everget/tradingview-pinescript-indicators.git
# etc.

import os
import re
from collections import Counter, defaultdict
import networkx as nx
import json

def extract_functions(code):
    ta_funcs = ['ta.' + m for m in re.findall(r'\bta\.(\w+)\s*\(', code)]
    legacy = [l.lower() for l in re.findall(r'\b(sma|ema|rma|wma|hma|alma|atr|rsi|macd|stoch|cci|mfi|obv|vwap|sar|crossover|crossunder|change|pivothigh|pivotlow|highest|lowest|stdev|variance|linreg|percentrank|correlation|covariance)\s*\(', code, re.I)]
    return list(set(ta_funcs + legacy))

def analyze_directory(root_dirs):
    all_funcs = Counter()
    zero_math = 0
    total_scripts = 0
    imports_count = 0
    cooc = defaultdict(Counter)
    script_examples = {}
    
    for root in root_dirs:
        if not os.path.exists(root):
            print(f"Warning: {root} not found, skip")
            continue
        for dirpath, _, filenames in os.walk(root):
            for f in filenames:
                if f.endswith(('.pine', '.pinescript')):
                    total_scripts += 1
                    path = os.path.join(dirpath, f)
                    try:
                        with open(path, 'r', encoding='utf-8', errors='ignore') as fh:
                            code = fh.read()
                    except Exception as e:
                        print(e)
                        continue
                    if re.search(r'^\s*import\s+', code, re.M):
                        imports_count += 1
                    funcs = extract_functions(code)
                    unique = set(funcs)
                    if len(unique) == 0:
                        zero_math += 1
                    for func in unique:
                        all_funcs[func] += 1
                    for f1 in unique:
                        for f2 in unique:
                            if f1 < f2:
                                cooc[f1][f2] += 1
                    if total_scripts <= 5:  # sample
                        script_examples[path] = list(unique)
    results = {
        'all_funcs': dict(all_funcs.most_common()),
        'zero_math': zero_math,
        'total_scripts': total_scripts,
        'imports': imports_count,
        'pct_zero': round(100 * zero_math / max(1, total_scripts), 1),
        'pct_imports': round(100 * imports_count / max(1, total_scripts), 1),
        'top10': all_funcs.most_common(10),
        'cooc_sample': {k: dict(list(v.items())[:5]) for k, v in list(cooc.items())[:10]},
        'examples': script_examples
    }
    return results, cooc

if __name__ == '__main__':
    roots = ['pinescript/indicators', 'tradingview-pinescript-indicators']  # adjust after clone
    results, cooc = analyze_directory(roots)
    print(json.dumps(results, indent=2))
    with open('analysis_results.json', 'w') as f:
        json.dump(results, f, indent=2)
    # Build graph
    G = nx.Graph()
    for func, count in results['all_funcs'].items():
        G.add_node(func, weight=count)
    for f1, others in cooc.items():
        for f2, w in others.items():
            G.add_edge(f1, f2, weight=w)
    nx.write_gexf(G, 'pine_kg.gexf')
    print('Graph saved to pine_kg.gexf. Nodes:', G.number_of_nodes(), 'Edges:', G.number_of_edges())
    print('Done. Top functions:', results['top10'])
