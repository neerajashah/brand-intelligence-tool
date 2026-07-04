from typing import Literal, TypedDict


class PrecedentResult(TypedDict, total=False):
    query: str
    title: str
    url: str
    snippet: str


class Finding(TypedDict, total=False):
    dimension: str
    description: str
    severity: Literal["low", "medium", "high"]
    direction: Literal["improved", "declined", "neutral", "aligned_with_success", "resembles_failure"]


class GraphState(TypedDict, total=False):
    brand_name: str
    brand_url: str | None
    instagram_handle: str | None
    input_mode: Literal["deck_upload", "auto_scrape"]
    deck_path: str | None
    brand_stage: Literal["established", "new_or_prelaunch"]

    scraped_content: dict[str, str]
    scout_sources_used: list[str]
    precedent_search_results: list[PrecedentResult] | None

    cbbe_score: dict
    kapferer_prism: dict
    uvp_statement: str
    voice_score: dict
    gap_report: str
    detected_category: str
    detected_positioning: str
    analysis_timestamp: str

    comparison_mode: Literal["self_history", "precedent"]
    prior_snapshot_id: str | None
    diff_findings: list[Finding]
    significant_change_detected: bool

    report_markdown: str
    report_mode: Literal["routine_update", "urgent_alert", "pattern_match"]

    node_errors: list[str]
