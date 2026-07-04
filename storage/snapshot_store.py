import json
import os
import sqlite3
import uuid
from typing import Optional

from graph.state import GraphState


def _db_path() -> str:
    return os.getenv("BRAND_SNAPSHOTS_DB", os.path.join(os.path.dirname(os.path.dirname(__file__)), "brand_snapshots.db"))


def _connect() -> sqlite3.Connection:
    connection = sqlite3.connect(_db_path())
    connection.row_factory = sqlite3.Row
    initialize_db(connection)
    return connection


def initialize_db(connection: sqlite3.Connection | None = None) -> None:
    schema_path = os.path.join(os.path.dirname(__file__), "schema.sql")
    with open(schema_path, "r", encoding="utf-8") as handle:
        schema_sql = handle.read()

    if connection is None:
        with _connect() as temp_connection:
            temp_connection.executescript(schema_sql)
            temp_connection.commit()
        return

    connection.executescript(schema_sql)
    connection.commit()


def get_latest_snapshot(brand_name: str) -> Optional[dict]:
    with _connect() as connection:
        row = connection.execute(
            "SELECT * FROM snapshots WHERE brand_name = ? ORDER BY analysis_timestamp DESC LIMIT 1",
            (brand_name,),
        ).fetchone()
    if row is None:
        return None
    return dict(row)


def save_snapshot(state: GraphState) -> str:
    snapshot_id = str(uuid.uuid4())
    with _connect() as connection:
        connection.execute(
            """
            INSERT INTO snapshots (
                id, brand_name, analysis_timestamp, detected_category, detected_positioning,
                cbbe_score, kapferer_prism, uvp_statement, voice_score, gap_report,
                comparison_mode, diff_findings, report_markdown
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                snapshot_id,
                state.get("brand_name", ""),
                state.get("analysis_timestamp", ""),
                state.get("detected_category", "other"),
                state.get("detected_positioning", "disruptor_challenger"),
                json.dumps(state.get("cbbe_score", {})),
                json.dumps(state.get("kapferer_prism", {})),
                state.get("uvp_statement", ""),
                json.dumps(state.get("voice_score", {})),
                state.get("gap_report", ""),
                state.get("comparison_mode", "precedent"),
                json.dumps(state.get("diff_findings", [])),
                state.get("report_markdown", ""),
            ),
        )
        connection.commit()
    return snapshot_id
