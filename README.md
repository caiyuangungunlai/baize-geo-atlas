# BAIZE GEO ATLAS｜白泽全球地理智慧平台

## 《地纪：天地山川与全球文明》THE GEOGRAPHY OF HEAVEN AND EARTH

> 上观天时，下察地势，中究人文。以经典为根，以山川为图，以数据为证，以AI为眼。
> 借AI之翼，立财富之基，守修行之魂。—— opc|白泽

**在线入口（手机点开）**：https://caiyuangungunlai.github.io/baize-geo-atlas/
立体地球悬浮于银河星系之中（棒旋星系盘、四条旋臂、星云与中央核球环抱地球，太阳系八条轨道立体环绕、行星沿轨运行，另有太阳、月亮绕地、云层大气），地球整体显示七大洲与五大洋标签，20处地点标注所属洲、相关大洋/水系及所在/流经/沿岸国家；点山川湖泊飞入立体特写模型，再点开详情介绍；十二卷六十章、地点档案、四层证据、书章阅读整体接入。

长期研究工程，非一次性电子书。两条并行主线：**考证线**（倪海厦先生《地纪》构想与公开观点为考证对象，无可靠出处不归于倪师名下，不假造遗稿）+ **原创线**（自建天地地理理论、研究方法与AI全球数据库）。

## 免费开放
全部免费开放使用。觉得有用可随意打赏：https://afdian.com/a/opcbaize（打赏自愿，不设收费档）。先沉淀积累、做背书，项目未验证前不收费；将来选定具体赚钱项目再由作者决定收款方式。

## 工程结构
- `frontend/atlas/` 宇宙立体地球入口（单文件、零外部依赖、内嵌真实高程）
- `book/` 十二卷六十章（第一卷第一章已成文，其余五十九章研究提纲，统一十二步模板）
- `data/` 知识底座：entities（20地点实体）/ chapters（60章）/ claims（80条四层论断）/ relations（知识图谱）/ sources（10数据源与授权）
- `database/` PostGIS schema + seed.sql（设计稿，未部署生产库）
- `ai/` 研究引擎（零依赖CLI，可直接运行）/ Agent规格 / 知识图谱构建 / 空间分析示例
- `research/` 古籍索引 / 原创假设 / 引用规范 / 地点档案模板
- `docs/` 项目章程 / 研究规范 / 数据字典 / 架构 / 价值与意义 / 全案汇总
- `commercial/` 内部商业样板（不对外收费、不对外销售）
- `tests/validate.py` 工程自检（卷章/实体/证据/链接完整性）

## 快速运行
```bash
python3 ai/retrieval/research_engine.py 昆仑
python3 ai/retrieval/research_engine.py --volume 2
python3 ai/knowledge-graph/build_graph.py
python3 tests/validate.py
```

## 四层证据
A 现代科学观测 / B 古籍文献 / C 传统理论模型 / D 原创假设与AI推演。禁止D级升级为A级事实；地理关系与文化关系不混为一谈。

## 状态（诚实标注）
知识底座与入口已成型：20处地点档案、60章框架、1章成文、研究引擎可运行。PostGIS未部署、遥感/气候等数据源未全量接入、五十九章待逐章撰写。未承诺任何收入。数据授权逐项标注，见 docs/data-dictionary.md 与 data/sources.json。

## 永久原则
尊古 · 求真 · 创新 · 通用
