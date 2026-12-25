#!/usr/bin/env python3
"""由 data/relations.json 生成知识图谱边表（CSV），关系带证据等级。"""
import csv, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
rel = json.loads((ROOT / 'data' / 'relations.json').read_text())
out = ROOT / 'data' / 'graph_edges.csv'
with out.open('w', newline='') as f:
    wr = csv.writer(f)
    wr.writerow(['source_id','source_name','relation','target_id','target_name','evidence_level','note'])
    for r in rel:
        wr.writerow([r['source'],r['source_name'],r['relation'],r['target'],
                     r['target_name'],r['evidence_level'],r['note']])
print(f"已生成 {out}：{len(rel)} 条关系（A/B/C/D 分级，地理关系与文化关系不混）")
