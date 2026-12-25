# 架构

全球数据源 → 采集ETL → 清洗标准化 → PostGIS / STAC遥感 / 文献知识库 → 全球地理知识图谱 → AI研究与RAG → 地理问答/空间关联/报告生成 → BAIZE GEO ATLAS + 《地纪》电子书

| 层 | 技术 | 用途 |
|---|---|---|
| 前端 | Next.js（入口为单文件WebGL立体地球，零外部依赖） | 地图与知识门户 |
| 地图 | WebGL自研渲染（内嵌DEM）/ 后期MapLibre | 交互地图 |
| 地理库 | PostgreSQL+PostGIS | 空间查询 |
| 数据包 | GeoPackage / GeoParquet | 交换/大规模分析 |
| 遥感 | STAC | 影像资产索引 |
| 存储 | S3兼容对象存储 | 影像DEM文献 |
| AI | LLM+RAG | 检索研究，回答带地图/来源/方法/不确定性 |
| 图谱 | Neo4j（后期） | 山川河流文明关联 |
| 工作流 | Python+API | 采集更新 |

现状：frontend/atlas/index.html 为宇宙立体地球入口（星空日月行星环绕、山川湖泊立体特写、十二卷六十章/地点档案/四层证据/书章阅读整体接入，零外部依赖）；data/*.json 为本地知识底座（20实体/60章/80论断/关系图谱/10数据源）；ai/retrieval/research_engine.py 为零依赖检索式研究引擎；PostGIS schema+seed 已备，未部署生产库。先统一知识底座，再开放查询/地图/AI。
