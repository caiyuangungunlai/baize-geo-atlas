-- BAIZE GEO ATLAS schema (PostgreSQL + PostGIS) 设计稿，未部署生产
CREATE EXTENSION IF NOT EXISTS postgis;

CREATE TABLE geo_entities (
  id TEXT PRIMARY KEY,              -- GEO-MTN-000001
  name TEXT NOT NULL, name_en TEXT,
  type TEXT NOT NULL,               -- mountain/river/city/region/resource/culture
  geometry GEOMETRY(Geometry,4326),
  country TEXT, summary TEXT,
  created_at TIMESTAMPTZ DEFAULT now(), updated_at TIMESTAMPTZ DEFAULT now()
);
CREATE INDEX idx_entities_geom ON geo_entities USING GIST(geometry);
CREATE INDEX idx_entities_type ON geo_entities(type);

CREATE TABLE geo_sources (
  source_id TEXT PRIMARY KEY, name TEXT, url TEXT,
  license TEXT, attribution TEXT, version TEXT, retrieved_at TIMESTAMPTZ
);
CREATE TABLE geo_observations (
  id BIGSERIAL PRIMARY KEY, entity_id TEXT REFERENCES geo_entities(id),
  metric TEXT, value DOUBLE PRECISION, unit TEXT, observed_at TIMESTAMPTZ,
  source_id TEXT REFERENCES geo_sources(source_id)
);
CREATE TABLE geo_assets (
  asset_id TEXT PRIMARY KEY, entity_id TEXT REFERENCES geo_entities(id),
  stac_id TEXT, kind TEXT, uri TEXT, source_id TEXT REFERENCES geo_sources(source_id)
);
CREATE TABLE geo_documents (
  id TEXT PRIMARY KEY, title TEXT, author TEXT, period TEXT,
  body TEXT, evidence_level CHAR(1) CHECK (evidence_level IN ('A','B','C','D'))
);
CREATE TABLE geo_claims (
  id TEXT PRIMARY KEY, claim TEXT NOT NULL,
  evidence_level CHAR(1) CHECK (evidence_level IN ('A','B','C','D')),
  status TEXT DEFAULT 'unverified', -- verified/disputed/unverified
  source_id TEXT REFERENCES geo_sources(source_id), reviewed_by TEXT
);
CREATE TABLE geo_relations (
  id BIGSERIAL PRIMARY KEY,
  source_entity TEXT REFERENCES geo_entities(id), relation TEXT,
  target_entity TEXT REFERENCES geo_entities(id),
  evidence_level CHAR(1) CHECK (evidence_level IN ('A','B','C','D')),
  source_id TEXT REFERENCES geo_sources(source_id)
);
CREATE TABLE geo_interpretations (
  id BIGSERIAL PRIMARY KEY, entity_id TEXT REFERENCES geo_entities(id),
  theory TEXT, interpretation TEXT, author TEXT,
  evidence_level CHAR(1) DEFAULT 'C'
);
CREATE TABLE geo_hypotheses (
  id TEXT PRIMARY KEY, hypothesis TEXT, method TEXT, result TEXT,
  status TEXT DEFAULT 'proposed', model_version TEXT, reviewed_by TEXT
);
CREATE TABLE geo_chapters (
  id TEXT PRIMARY KEY, volume INT, chapter INT, title TEXT,
  path TEXT, status TEXT DEFAULT 'draft'
);
CREATE TABLE geo_revisions (
  id BIGSERIAL PRIMARY KEY, object_id TEXT, version INT,
  change_note TEXT, updated_at TIMESTAMPTZ DEFAULT now(), updated_by TEXT
);

-- 样板实体（昆仑山）
INSERT INTO geo_entities(id,name,name_en,type,geometry,country,summary) VALUES
('GEO-MTN-000001','昆仑山脉','Kunlun Mountains','mountain',
 ST_GeomFromText('POINT(94.05 35.63)',4326),'CN','亚洲中部山系样板档案，坐标为昆仑山口示意点')
ON CONFLICT (id) DO NOTHING;
