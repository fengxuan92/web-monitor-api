"""FastAPI entry point for the Web Monitor API."""

from fastapi import FastAPI, Query
from pydantic import BaseModel, HttpUrl

from .analysis import summary_report
from .monitor import check_site
from .storage import get_recent, save_check

app = FastAPI(
    title="Web Monitor API",
    description=(
        "Check website availability, store the results in SQLite, "
        "and report uptime statistics."
    ),
    version="1.0.0",
)


class SiteRequest(BaseModel):
    url: HttpUrl


@app.get("/")
def root() -> dict:
    return {"service": "Web Monitor API", "docs": "/docs"}


@app.post("/check")
def check(site: SiteRequest) -> dict:
    """Check a URL, record the result, and return the details."""
    result = check_site(str(site.url))
    save_check(result)
    return result


@app.get("/checks")
def list_checks(limit: int = Query(default=10, ge=1, le=100)) -> list[dict]:
    """Return the most recent checks."""
    return get_recent(limit)


@app.get("/report")
def report() -> dict:
    """Return uptime statistics across all recorded checks."""
    return summary_report()
