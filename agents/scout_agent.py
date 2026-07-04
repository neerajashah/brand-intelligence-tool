import os
from typing import Any

from tools.scrape_tool import extract_text_from_pdf, fetch_instagram_captions, fetch_text
from tools.search_tool import search_web
from config.categories import CATEGORY_LOOKUP, POSITIONING_LOOKUP, CATEGORY_TAXONOMY, POSITIONING_TAXONOMY
from graph.state import GraphState


def _build_query(category: str, positioning: str, brand_stage: str, index: int) -> str:
    category_phrase = CATEGORY_LOOKUP.get(category, "")
    positioning_phrase = POSITIONING_LOOKUP.get(positioning, "")
    if index == 1:
        if category_phrase:
            return f'{category_phrase} {positioning_phrase} brand success case study'.strip()
        return f'{positioning_phrase} brand success case study'.strip()
    if index == 2:
        if category_phrase:
            return f'{category_phrase} {positioning_phrase} brand failure OR shut down OR rebrand'.strip()
        return f'{positioning_phrase} brand failure OR shut down OR rebrand'.strip()
    if index == 3:
        if category_phrase:
            return f'{category_phrase} brand launch strategy {brand_stage}'.strip()
        return f'brand launch strategy {brand_stage}'.strip()
    if index == 4:
        return f'{positioning_phrase} branding mistakes'.strip()
    return ""


def scout_initial_ingest(state: GraphState) -> GraphState:
    state = dict(state)
    state.setdefault("node_errors", [])
    scraped_content = {"site": "", "instagram": "", "reviews": ""}
    sources_used: list[str] = []

    try:
        if state.get("input_mode") == "deck_upload":
            text = extract_text_from_pdf(state.get("deck_path") or "")
            scraped_content["site"] = text
            if text:
                sources_used.append("deck")
        else:
            brand_url = state.get("brand_url")
            if brand_url:
                site_text = fetch_text(brand_url)
                scraped_content["site"] = site_text
                if site_text:
                    sources_used.append("site")
            instagram_handle = state.get("instagram_handle")
            if instagram_handle:
                instagram_text = fetch_instagram_captions(instagram_handle)
                scraped_content["instagram"] = instagram_text
                if instagram_text:
                    sources_used.append("instagram")
            brand_name = state.get("brand_name", "")
            if brand_name:
                search_query = f'{brand_name} reviews'
                review_results = search_web(search_query, max_results=3)
                review_snippets = "\n".join(result.get("snippet", "") for result in review_results if result.get("snippet"))
                scraped_content["reviews"] = review_snippets
                if review_snippets:
                    sources_used.append("reviews")
    except Exception as exc:
        state["node_errors"] = list(state.get("node_errors", [])) + [f"scout_initial_ingest: {exc}"]

    state["scraped_content"] = scraped_content
    state["scout_sources_used"] = sources_used
    return state


def scout_precedent_search(state: GraphState) -> GraphState:
    state = dict(state)
    state.setdefault("node_errors", [])
    category = state.get("detected_category", "other") or "other"
    positioning = state.get("detected_positioning", "disruptor_challenger") or "disruptor_challenger"
    brand_stage = state.get("brand_stage", "new_or_prelaunch")

    queries = []
    for index in range(1, 5):
        query = _build_query(category, positioning, brand_stage, index)
        if query:
            queries.append(query)
    queries = queries[:4]

    results = []
    seen_urls = set()
    for query in queries:
        for result in search_web(query, max_results=3):
            url = result.get("url", "")
            if not url or url in seen_urls:
                continue
            seen_urls.add(url)
            results.append({
                "query": query,
                "title": result.get("title", "Untitled"),
                "url": url,
                "snippet": result.get("snippet", ""),
            })
            if len(results) >= 12:
                break
        if len(results) >= 12:
            break

    state["precedent_search_results"] = results
    return state
