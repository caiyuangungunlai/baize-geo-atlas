# 架构

全球数据源 → 采集ETL → 清洗标准化 → PostGIS / STAC遥感 / 文献知识库 → 全球地理知识图谱 → AI研究与RAG → 地理问答/空间关联/报告生成 → BAIZE GEO ATLAS + 《地纪》电子书

| 层 | 技术 | 用途 |
|---|---|---|
| 前端 | Next.js（MVP先单文件Leaflet） | 地图与知识门户 |
| 地图 | MapLibre GL JS（MVP Leaflet+OSM） | 交互地图 |
| 地理库 | PostgreSQL+PostGIS | 空间查询 |
| 数据包 | GeoPackage / GeoParquet | 交换/大规模分析 |
| 遥感 | STAC | 影像资产索引 |
| 存储 | S3兼容对象存储 | 影像DEM文献 |
| AI | LLM+RAG | 检索研究，回答带地图/来源/方法/不确定性 |
| 图谱 | Neo4j（后期） | 山川河流文明关联 |
| 工作流 | Python+API | 采集更新 |

MVP现状：frontend/atlas/index.html 单文件原型；schema 已设计未部署生产库。先统一知识底座，再开放查询/地图/AI。
