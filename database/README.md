# 数据库

PostgreSQL + PostGIS 设计稿（未部署生产库，诚实标注）。

- `schemas/schema.sql`：geo_entities / geo_observations / geo_sources / geo_assets / geo_documents / geo_claims / geo_relations / geo_interpretations / geo_hypotheses / geo_chapters / geo_revisions。
- `seed.sql`：与 `data/*.json` 同源生成的种子数据（20 地点实体、60 章、80 条四层论断、10 数据源）。
- 实体编号：GEO-MTN 山脉 / GEO-RIV 河流 / GEO-LAK 湖泊 / GEO-REG 区域 / GEO-CITY 城市 / GEO-RES 资源 / GEO-CUL 文化遗址，永不复用。
- 关系必须带来源与证据等级（A/B/C/D），地理关系与文化关系不混为一谈。

本地无数据库时，`data/*.json` 即知识底座，AI研究引擎直接读它。
