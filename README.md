# Web Monitor API

> Portfolio project by **Jack Feng** — Python developer (backend, automation & network tools).

A small but complete Python backend service that checks website availability,
extracts page metadata, stores results in SQLite, and reports uptime statistics.

Built to demonstrate:

- **Backend development** — FastAPI, Pydantic, REST API design
- **Web scraping / networking** — HTTP requests + HTML parsing with BeautifulSoup
- **Data processing** — pandas for uptime analytics
- **Testing** — pytest with FastAPI's TestClient

## Features

| Method | Endpoint   | Description                                              |
| ------ | ---------- | -------------------------------------------------------- |
| GET    | `/`        | Service info                                             |
| POST   | `/check`   | Check a URL, record it, return status/response time/title |
| GET    | `/checks`  | List recent checks (`?limit=10`)                          |
| GET    | `/report`  | Uptime %, failure count, average response time            |

Interactive API documentation is auto-generated at `/docs`.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Then open http://127.0.0.1:8000/docs and try:

```bash
curl -X POST http://127.0.0.1:8000/check \
     -H "Content-Type: application/json" \
     -d '{"url": "https://example.com"}'

curl http://127.0.0.1:8000/report
```

## Run the tests

```bash
pytest
```

## Project structure

```
web-monitor-api/
├── app/
│   ├── __init__.py
│   ├── main.py       # FastAPI routes and request models
│   ├── monitor.py    # HTTP check + title scraping
│   ├── storage.py    # SQLite persistence
│   └── analysis.py   # pandas uptime report
├── tests/
│   └── test_main.py
├── requirements.txt
└── README.md
```
