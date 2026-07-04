import argparse
import os

from graph.graph_builder import run_graph
from graph.state import GraphState


def build_initial_state(brand_name: str, brand_url: str | None, instagram_handle: str | None, input_mode: str, deck_path: str | None, brand_stage: str) -> GraphState:
    return {
        "brand_name": brand_name,
        "brand_url": brand_url,
        "instagram_handle": instagram_handle,
        "input_mode": input_mode,  # type: ignore[arg-type]
        "deck_path": deck_path,
        "brand_stage": brand_stage,  # type: ignore[arg-type]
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


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the brand intelligence graph")
    parser.add_argument("--brand-name", required=True)
    parser.add_argument("--brand-url")
    parser.add_argument("--instagram-handle")
    parser.add_argument("--input-mode", choices=["deck_upload", "auto_scrape"], default="auto_scrape")
    parser.add_argument("--deck-path")
    parser.add_argument("--brand-stage", choices=["established", "new_or_prelaunch"], default="new_or_prelaunch")
    args = parser.parse_args()

    state = build_initial_state(
        brand_name=args.brand_name,
        brand_url=args.brand_url,
        instagram_handle=args.instagram_handle,
        input_mode=args.input_mode,
        deck_path=args.deck_path,
        brand_stage=args.brand_stage,
    )
    result = run_graph(state)
    print(result.get("report_markdown", ""))


if __name__ == "__main__":
    main()
