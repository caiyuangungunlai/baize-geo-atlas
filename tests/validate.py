#!/usr/bin/env python3
"""《地纪》工程自检：卷章/实体/证据/关系/文件完整性。"""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[1]
def load(n): return json.loads((ROOT/'data'/n).read_text())
ent, ch, rel, src, clm = load('entities.json'), load('chapters.json'), load('relations.json'), load('sources.json'), load('claims.json')
errs = []
if len(ch) != 60: errs.append(f'章节应为60，实为{len(ch)}')
if len({c['volume'] for c in ch}) != 12: errs.append('卷数应为12')
for c in ch:
    if not (ROOT/c['path']).exists(): errs.append('缺章文件 '+c['path'])
ids = {e['entity_id'] for e in ent}
if len(ids) != len(ent): errs.append('实体编号重复')
for e in ent:
    for k in ['continent','ocean','countries']:
        if not e.get(k): errs.append(f"{e['name']} 缺{k}")
    for lv in 'ABCD':
        if not e['evidence'].get(lv): errs.append(f"{e['name']} 缺{lv}层证据")
for r in rel:
    if r['evidence_level'] not in 'ABCD': errs.append('关系证据等级非法')
for c in clm:
    if c['evidence_level'] not in 'ABCD': errs.append('论断证据等级非法')
atlas = (ROOT/'frontend/atlas/index.html').read_text()
shj=load('shanhaijing.json')
if len(shj)!=33: errs.append(f'山海经应为33处，实为{len(shj)}')
for part in ['五藏山经','海外经','海内经','大荒经']:
    if not any(x['part'].startswith(part) for x in shj): errs.append('山海经缺'+part)
for x in shj:
    for k in ['quote_B','myth_C','modern_A_or_unresolved','certainty']:
        if not x.get(k): errs.append(x['name']+' 缺'+k)
for k in ['SHJ_SITES','showShj','openShjChapter','renderShj','VOLUMES','enterLocal','drawCosmos','buildLocal','openChapter','WORLD_LABELS','geoHTML','galaxyBuf','solarOrbits','drawSolarSystem']:
    if k not in atlas: errs.append('入口缺 '+k)
for bad in ['http://','https://cdn','unpkg','maplibre']:
    if bad in atlas.lower(): errs.append('入口不应有外部依赖：'+bad)
print(f"山海经{len(shj)} 实体{len(ent)} 章{len(ch)} 论断{len(clm)} 关系{len(rel)} 数据源{len(src)}")
if errs:
    print('自检失败：'); [print(' -',e) for e in errs]; sys.exit(1)
print('自检通过：十二卷六十章、地点档案、四层证据、知识图谱、零外部依赖入口完整。')
