from langgraph.graph import END, START, StateGraph
from langgraph.checkpoint.memory import MemorySaver

from agents.analyst_agent import analyst_agent
from agents.reporter_agent import reporter_agent
from agents.scout_agent import scout_initial_ingest, scout_precedent_search
from agents.watcher_agent import watcher_precedent_mode, watcher_self_history_mode
from graph.state import GraphState
from storage.snapshot_store import save_snapshot, get_latest_snapshot


def check_snapshot_history(state: GraphState) -> str:
    brand_name = state.get("brand_name", "")
    prior_snapshot = get_latest_snapshot(brand_name)
    if prior_snapshot is not None:
        state["comparison_mode"] = "self_history"
        state["prior_snapshot_id"] = prior_snapshot.get("id")
        return "watcher_self_history_mode"

    state["comparison_mode"] = "precedent"
    return "scout_precedent_search"


def check_significance(state: GraphState) -> str:
    findings = state.get("diff_findings", []) or []
    if any(item.get("severity") == "high" for item in findings):
        state["report_mode"] = "urgent_alert"
    elif state.get("comparison_mode") == "precedent":
        state["report_mode"] = "pattern_match"
    else:
        state["report_mode"] = "routine_update"
    return "reporter"


def save_snapshot_node(state: GraphState) -> GraphState:
    state = dict(state)
    state["snapshot_id"] = save_snapshot(state)
    return state


def build_graph():
    builder = StateGraph(GraphState)
    builder.add_node("scout_initial_ingest", scout_initial_ingest)
    builder.add_node("analyst", analyst_agent)
    builder.add_node("scout_precedent_search", scout_precedent_search)
    builder.add_node("watcher_self_history_mode", watcher_self_history_mode)
    builder.add_node("watcher_precedent_mode", watcher_precedent_mode)
    builder.add_node("reporter", reporter_agent)
    builder.add_node("save_snapshot", save_snapshot_node)

    builder.add_edge(START, "scout_initial_ingest")
    builder.add_edge("scout_initial_ingest", "analyst")
    builder.add_conditional_edges(
        "analyst",
        check_snapshot_history,
        {
            "watcher_self_history_mode": "watcher_self_history_mode",
            "scout_precedent_search": "scout_precedent_search",
        },
    )
    builder.add_edge("scout_precedent_search", "watcher_precedent_mode")
    builder.add_conditional_edges(
        "watcher_self_history_mode",
        check_significance,
        {"reporter": "reporter"},
    )
    builder.add_conditional_edges(
        "watcher_precedent_mode",
        check_significance,
        {"reporter": "reporter"},
    )
    builder.add_edge("reporter", "save_snapshot")
    builder.add_edge("save_snapshot", END)

    return builder.compile(checkpointer=MemorySaver())


def run_graph(state: GraphState):
    graph = build_graph()
    config = {"configurable": {"thread_id": state.get("brand_name", "default")}}
    return graph.invoke(state, config=config)
