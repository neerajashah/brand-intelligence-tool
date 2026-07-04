from graph.state import GraphState


def reporter_agent(state: GraphState) -> GraphState:
    state = dict(state)
    state.setdefault("node_errors", [])
    brand_name = state.get("brand_name", "Unknown brand")
    analysis_date = state.get("analysis_timestamp", "unknown")
    comparison_mode = state.get("comparison_mode", "precedent")
    findings = state.get("diff_findings", [])
    gap_report = state.get("gap_report", "")
    sources = []

    scraped = state.get("scraped_content", {}) or {}
    for key, value in scraped.items():
        if value:
            sources.append(f"{key}: {value[:80]}")
    precedent_results = state.get("precedent_search_results") or []
    for item in precedent_results:
        if item.get("url"):
            sources.append(item.get("url", ""))

    partial_notice = ""
    if state.get("node_errors"):
        partial_notice = "\n\n> Partial results: some upstream steps failed, so this report reflects the best available output."

    if state.get("report_mode") == "urgent_alert":
        lead = "## Urgent Alert\n\n"
        lead += f"The latest review for {brand_name} surfaced high-severity changes that deserve attention."
    elif state.get("report_mode") == "pattern_match":
        lead = "## Pattern Match\n\n"
        lead += f"This report compares {brand_name} with precedent case studies and observed brand patterns."
    else:
        lead = "## Routine Update\n\n"
        lead += f"This routine update summarizes the current state of {brand_name}."

    sections = [lead, partial_notice]
    sections.append(f"- Brand: {brand_name}")
    sections.append(f"- Analysis date: {analysis_date}")
    sections.append(f"- Comparison mode: {comparison_mode}")
    sections.append("")

    sections.append("### Findings")
    if findings:
        for finding in findings:
            sections.append(f"- {finding.get('dimension', 'Unknown')}: {finding.get('description', '')} ({finding.get('severity', 'low')}/{finding.get('direction', 'neutral')})")
    else:
        sections.append("- No comparative findings were generated.")

    sections.append("")
    sections.append("### Gap Report")
    sections.append(gap_report or "No gap report available.")
    sections.append("")
    sections.append("### Sources")
    if sources:
        sections.extend([f"- {source}" for source in sources])
    else:
        sections.append("- No source attribution was available.")

    state["report_markdown"] = "\n".join(sections).strip()
    return state
