import os
import tempfile

from graph.graph_builder import check_significance, check_snapshot_history
from graph.state import GraphState
from storage.snapshot_store import save_snapshot


def make_state(**overrides):
    state: GraphState = {
        "brand_name": "Example Brand",
        "brand_url": "https://example.com",
        "instagram_handle": None,
        "input_mode": "auto_scrape",
        "deck_path": None,
        "brand_stage": "new_or_prelaunch",
        "scraped_content": {"site": "", "instagram": "", "reviews": ""},
        "scout_sources_used": [],
        "precedent_search_results": None,
        "cbbe_score": {},
        "kapferer_prism": {},
        "uvp_statement": "",
        "voice_score": {},
        "gap_report": "",
        "detected_category": "other",
        "detected_positioning": "disruptor_challenger",
        "analysis_timestamp": "",
        "comparison_mode": "precedent",
        "prior_snapshot_id": None,
        "diff_findings": [],
        "significant_change_detected": False,
        "report_markdown": "",
        "report_mode": "routine_update",
        "node_errors": [],
    }
    state.update(overrides)
    return state


def test_check_snapshot_history_routes_to_precedent_when_no_history(monkeypatch):
    monkeypatch.setattr("graph.graph_builder.get_latest_snapshot", lambda brand_name: None)
    state = make_state()

    next_node = check_snapshot_history(state)

    assert next_node == "scout_precedent_search"
    assert state["comparison_mode"] == "precedent"


def test_check_snapshot_history_routes_to_self_history_when_history_exists(monkeypatch):
    monkeypatch.setattr("graph.graph_builder.get_latest_snapshot", lambda brand_name: {"id": "snap-1"})
    state = make_state()

    next_node = check_snapshot_history(state)

    assert next_node == "watcher_self_history_mode"
    assert state["comparison_mode"] == "self_history"


def test_check_significance_sets_urgent_alert_for_high_severity():
    state = make_state(diff_findings=[{"dimension": "CBBE", "description": "Major shift", "severity": "high", "direction": "improved"}])

    next_node = check_significance(state)

    assert next_node == "reporter"
    assert state["report_mode"] == "urgent_alert"


def test_save_snapshot_persists_to_sqlite_file(tmp_path, monkeypatch):
    db_path = tmp_path / "brand_snapshots.db"
    monkeypatch.setenv("BRAND_SNAPSHOTS_DB", str(db_path))

    state = make_state(analysis_timestamp="2026-07-03T00:00:00", cbbe_score={"score": 80})
    snapshot_id = save_snapshot(state)

    assert snapshot_id
    assert db_path.exists()
    assert os.path.getsize(db_path) > 0
