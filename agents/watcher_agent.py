import json
from datetime import datetime, timezone

from graph.state import GraphState
from storage.snapshot_store import get_latest_snapshot

try:
    from langchain_google_genai import ChatGoogleGenerativeAI
except Exception:  # pragma: no cover - dependency fallback for local tests
    ChatGoogleGenerativeAI = None


def _build_self_history_findings(state: GraphState, prior_snapshot: dict) -> list[dict]:
    fallback = [
        {"dimension": "CBBE", "description": "No change detected.", "severity": "low", "direction": "neutral"},
        {"dimension": "Kapferer", "description": "No change detected.", "severity": "low", "direction": "neutral"},
        {"dimension": "Voice", "description": "No change detected.", "severity": "low", "direction": "neutral"},
        {"dimension": "Gap Report", "description": "No change detected.", "severity": "low", "direction": "neutral"},
    ]
    if ChatGoogleGenerativeAI is None:
        return fallback

    try:
        llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.0)
        prompt = f"""
        Compare the current brand analysis against the previous snapshot.
        Current analysis:
        {json.dumps(state.get('cbbe_score', {}), indent=2)}
        {json.dumps(state.get('kapferer_prism', {}), indent=2)}
        {json.dumps(state.get('voice_score', {}), indent=2)}
        {json.dumps(state.get('gap_report', ''), indent=2)}

        Prior snapshot:
        {json.dumps(prior_snapshot.get('cbbe_score', {}), indent=2)}
        {json.dumps(prior_snapshot.get('kapferer_prism', {}), indent=2)}
        {json.dumps(prior_snapshot.get('voice_score', {}), indent=2)}
        {json.dumps(prior_snapshot.get('gap_report', ''), indent=2)}

        Return a compact JSON array with four objects, one per dimension: CBBE, Kapferer, Voice, Gap Report.
        Each object must have dimension, description, severity, direction.
        Severity must be low, medium, or high.
        Direction must be improved, declined, neutral.
        """
        response = llm.invoke(prompt)
        content = response.content if hasattr(response, "content") else str(response)
        payload = json.loads(content)
        return payload if isinstance(payload, list) else fallback
    except Exception:
        return fallback


def _build_precedent_findings(state: GraphState) -> list[dict]:
    fallback = [
        {"dimension": "CBBE", "description": "No strong precedent match detected.", "severity": "low", "direction": "neutral"},
        {"dimension": "Kapferer", "description": "No strong precedent match detected.", "severity": "low", "direction": "neutral"},
        {"dimension": "UVP", "description": "No strong precedent match detected.", "severity": "low", "direction": "neutral"},
        {"dimension": "Voice", "description": "No strong precedent match detected.", "severity": "low", "direction": "neutral"},
    ]
    if ChatGoogleGenerativeAI is None:
        return fallback

    try:
        llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.0)
        precedent_results = state.get("precedent_search_results") or []
        prompt = f"""
        Compare the current brand positioning to the precedent search results below.
        Current brand:
        CBBE: {json.dumps(state.get('cbbe_score', {}), indent=2)}
        Kapferer: {json.dumps(state.get('kapferer_prism', {}), indent=2)}
        UVP: {state.get('uvp_statement', '')}

        Precedents:
        {json.dumps(precedent_results[:8], indent=2)}

        Return a compact JSON array with four objects: CBBE, Kapferer, UVP, Voice.
        Each object must have dimension, description, severity, direction.
        Severity must be low, medium, or high.
        Direction must be aligned_with_success, resembles_failure, or neutral.
        """
        response = llm.invoke(prompt)
        content = response.content if hasattr(response, "content") else str(response)
        payload = json.loads(content)
        return payload if isinstance(payload, list) else fallback
    except Exception:
        return fallback


def watcher_self_history_mode(state: GraphState) -> GraphState:
    state = dict(state)
    state.setdefault("node_errors", [])
    prior_snapshot = get_latest_snapshot(state.get("brand_name", ""))
    if prior_snapshot is None:
        state["node_errors"] = list(state.get("node_errors", [])) + ["watcher_self_history_mode: no prior snapshot available"]
        state["diff_findings"] = []
        state["significant_change_detected"] = False
        state["comparison_mode"] = "self_history"
        state["prior_snapshot_id"] = None
        return state

    findings = _build_self_history_findings(state, prior_snapshot)
    state["comparison_mode"] = "self_history"
    state["prior_snapshot_id"] = prior_snapshot.get("id")
    state["diff_findings"] = findings
    state["significant_change_detected"] = any(item.get("severity") == "high" for item in findings)
    return state


def watcher_precedent_mode(state: GraphState) -> GraphState:
    state = dict(state)
    state.setdefault("node_errors", [])
    findings = _build_precedent_findings(state)
    state["comparison_mode"] = "precedent"
    state["prior_snapshot_id"] = None
    state["diff_findings"] = findings
    state["significant_change_detected"] = any(item.get("severity") == "high" for item in findings)
    return state
