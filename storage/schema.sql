CREATE TABLE IF NOT EXISTS snapshots (
  id TEXT PRIMARY KEY,
  brand_name TEXT NOT NULL,
  analysis_timestamp TEXT NOT NULL,
  detected_category TEXT NOT NULL,
  detected_positioning TEXT NOT NULL,
  cbbe_score TEXT NOT NULL,
  kapferer_prism TEXT NOT NULL,
  uvp_statement TEXT NOT NULL,
  voice_score TEXT NOT NULL,
  gap_report TEXT NOT NULL,
  comparison_mode TEXT NOT NULL,
  diff_findings TEXT NOT NULL,
  report_markdown TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_brand_name_timestamp
  ON snapshots (brand_name, analysis_timestamp DESC);
