# 数据字典

## 实体编号规范
GEO-MTN-000001 山脉 / GEO-RIV- 河流 / GEO-CITY- 城市 / GEO-REG- 区域 / GEO-RES- 资源 / GEO-CUL- 文化遗址。编号永不复用，对象可连章节、坐标、文献、AI结果。

## 数据源与授权（接入前逐项核许可、署名、分发限制、更新时间、版本）
| 对象 | 来源 | 授权要点 |
|---|---|---|
| 地名道路河流 | OpenStreetMap | ODbL，须署名，衍生数据库同许可 |
| 高程山脉 | USGS SRTM | 公共领域倾向，记录水平/垂直基准，不混不同高程 |
| 卫星影像 | Copernicus | 免费开放，须署名 |
| 地球环境 | Earth Engine | 平台条款，商用需核 |
| 气候 | WorldClim | CC BY，署名 |
| 人口 | WorldPop | CC BY，署名 |
| 农业 | FAOSTAT | 署名，核条款 |
| 经济 | World Bank Data | CC BY 4.0 |
| 边界 | Natural Earth | 公共领域 |
| 地质 | USGS | 公共领域倾向 |

可访问≠可不受限制商用。转售第三方数据前必须核授权。

## 核心表
geo_entities / geo_observations / geo_sources / geo_assets / geo_documents / geo_claims / geo_relations / geo_interpretations / geo_hypotheses / geo_chapters / geo_revisions。关系必须带来源与证据等级。字段见 database/schemas/schema.sql。
