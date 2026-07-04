import os
from typing import Any

import requests


def search_web(query: str, max_results: int = 3) -> list[dict[str, str]]:
    api_key = os.getenv("TAVILY_API_KEY")
    if api_key:
        try:
            response = requests.post(
                "https://api.tavily.com/search",
                json={"api_key": api_key, "query": query, "search_depth": "basic", "max_results": max_results},
                timeout=15,
            )
            response.raise_for_status()
            payload = response.json()
            results = payload.get("results", [])
            return [
                {
                    "title": item.get("title", "Untitled"),
                    "url": item.get("url", ""),
                    "snippet": item.get("content", item.get("snippet", "")),
                }
                for item in results[:max_results]
            ]
        except Exception:
            pass

    return [
        {
            "title": f"Search result for: {query}",
            "url": "https://example.com/search",
            "snippet": "No live search results were available, so a placeholder result was used.",
        }
    ]
