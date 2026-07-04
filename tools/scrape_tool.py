import os
import re
from typing import Any

import requests


def fetch_text(url: str, timeout: int = 15) -> str:
    if not url:
        return ""
    try:
        response = requests.get(url, timeout=timeout, headers={"User-Agent": "Mozilla/5.0"})
        if response.status_code in {403, 404}:
            return ""
        response.raise_for_status()
    except requests.Timeout:
        return ""
    except requests.RequestException:
        return ""

    text = re.sub(r"\s+", " ", response.text)
    return text[:12000]


def fetch_instagram_captions(handle: str | None, timeout: int = 15) -> str:
    if not handle:
        return ""
    url = f"https://www.instagram.com/{handle}/"
    html = fetch_text(url, timeout=timeout)
    if not html:
        return ""
    return re.sub(r"\s+", " ", html)[:12000]


def extract_text_from_pdf(path: str) -> str:
    if not path or not os.path.exists(path):
        return ""
    try:
        from langchain_community.document_loaders import PyPDFLoader

        loader = PyPDFLoader(path)
        documents = loader.load()
        return "\n\n".join(doc.page_content for doc in documents)
    except Exception:
        try:
            import PyPDF2

            reader = PyPDF2.PdfReader(path)
            return "\n\n".join(page.extract_text() or "" for page in reader.pages)
        except Exception:
            return ""
