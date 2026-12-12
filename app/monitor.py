"""Website availability checks: HTTP request + light metadata scraping."""

import time

import requests
from bs4 import BeautifulSoup

HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; WebMonitor/1.0)"}


def _extract_title(html: str) -> str | None:
    soup = BeautifulSoup(html, "html.parser")
    if soup.title and soup.title.string:
        return soup.title.string.strip()
    return None


def check_site(url: str, timeout: int = 10) -> dict:
    """Fetch a URL and return its status, response time, and page title."""
    started = time.time()
    checked_at = time.strftime("%Y-%m-%d %H:%M:%S")

    try:
        response = requests.get(url, headers=HEADERS, timeout=timeout)
        response_ms = round((time.time() - started) * 1000)

        content_type = response.headers.get("Content-Type", "")
        title = None
        if "text/html" in content_type:
            title = _extract_title(response.text)

        return {
            "url": url,
            "status_code": response.status_code,
            "ok": response.ok,
            "response_time_ms": response_ms,
            "title": title,
            "content_length": len(response.content),
            "checked_at": checked_at,
        }
    except requests.RequestException as exc:
        return {
            "url": url,
            "status_code": None,
            "ok": False,
            "response_time_ms": None,
            "title": None,
            "error": str(exc),
            "checked_at": checked_at,
        }
