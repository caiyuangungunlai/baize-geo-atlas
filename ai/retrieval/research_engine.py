#!/usr/bin/env python3
"""BAIZE GEO ATLAS 本地AI研究引擎（零依赖原型）。

读 data/entities.json / chapters.json / relations.json / sources.json 与 book/ 正文，
按关键词检索，回答带：地点/卷章、四层证据、数据来源、不确定性。
这是可复核的检索式研究助手，不冒充大模型结论；D级永远标注为假设/传统解释。

用法：
  python3 ai/retrieval/research_engine.py 昆仑
  python3 ai/retrieval/research_engine.py --place baikal
  python3 ai/retrieval/research_engine.py --volume 2
  python3 ai/retrieval/research_engine.py --graph kunlun
  python3 ai/retrieval/research_engine.py --stats
"""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
def load(name):
    return json.loads((ROOT / 'data' / name).read_text())
ENT = load('entities.json'); CH = load('chapters.json')
REL = load('relations.json'); SRC = load('sources.json')
LV = {'A': 'A 现代实测', 'B': 'B 历史文献', 'C': 'C 文化记录', 'D': 'D 传统解释（非科学结论）'}

def show_place(e):
    print(f"\n【{e['name']}】{e['entity_id']} · {e['meta']} · {e['lon']}°, {e['lat']}°")
    print('所属卷：' + '、'.join(f"第{v}卷" for v in e['volumes']))
    for lv in 'ABCD':
        print(f"  {LV[lv]}：{e['evidence'][lv]}")

def search(q):
    hits = [e for e in ENT if q in e['name'] or q in e['meta'] or
            any(q in e['evidence'][lv] for lv in 'ABCD')]
    chs = [c for c in CH if q in c['title'] or q in c['volume_title']]
    print(f"查询「{q}」：地点档案 {len(hits)} 处，卷章 {len(chs)} 章")
    for e in hits: show_place(e)
    for c in chs:
        print(f"\n【{c['id']}】第{c['volume']}卷《{c['volume_title']}》第{c['chapter']}章 {c['title']}"
              f"（{'已成文' if c['status']=='written' else '提纲'}）{c['path']}")
    if not hits and not chs:
        print('无命中。换一个山川、湖泊或卷名试试；无档案不编造。')
    print('\n数据来源：内嵌高程源于 SRTM/Terrarium 公开数据（0.5°网格）；'
          '完整数据源与授权见 data/sources.json。')
    print('不确定性：A级为公开知识摘要，引用前请核原始数据；D级为传统解释/假设，禁止升级为事实。')

def graph(pid):
    e = next((x for x in ENT if x['id'] == pid or x['name'] == pid), None)
    if not e: print('未找到该地点'); return
    show_place(e)
    print('\n知识关系（带证据等级）：')
    for r in REL:
        if r['source'] == e['entity_id'] or r['target'] == e['entity_id']:
            print(f"  {r['source_name']} —[{r['relation']}·{r['evidence_level']}级]→ {r['target_name']}")

def volume(n):
    chs = [c for c in CH if c['volume'] == n]
    if not chs: print('卷号应为 1-12'); return
    print(f"第{n}卷《{chs[0]['volume_title']}》五章：")
    for c in chs:
        print(f"  {c['chapter']}. {c['title']}（{'已成文' if c['status']=='written' else '提纲'}）")
    ids = set(chs[0]['related_places'])
    print('关联山川：' + '、'.join(e['name'] for e in ENT if e['id'] in ids))

def stats():
    print(f"地点档案 {len(ENT)} · 卷章 {len(CH)}（已成文 {sum(c['status']=='written' for c in CH)}）"
          f" · 知识关系 {len(REL)} · 数据源 {len(SRC)}")

if __name__ == '__main__':
    a = sys.argv[1:]
    if not a: print(__doc__); stats()
    elif a[0] == '--place': show_place(next(e for e in ENT if e['id'] == a[1]))
    elif a[0] == '--volume': volume(int(a[1]))
    elif a[0] == '--graph': graph(a[1])
    elif a[0] == '--stats': stats()
    else: search(' '.join(a))
