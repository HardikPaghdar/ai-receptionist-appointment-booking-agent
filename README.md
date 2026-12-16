# AI Receptionist

A service business needs to show available slots, confirm one booking per slot and allow cancellation without manual scheduling.

[![CI](https://github.com/HardikPaghdar/ai-receptionist-appointment-booking-agent/actions/workflows/ci.yml/badge.svg)](https://github.com/HardikPaghdar/ai-receptionist-appointment-booking-agent/actions)

## Visual overview

![AI Receptionist workflow illustration](docs/screenshots/workflow-preview.svg)

*Illustrative preview of supported workflow outcomes, not a captured browser screenshot.*

## Run locally

```bash
git clone https://github.com/HardikPaghdar/ai-receptionist-appointment-booking-agent.git
cd ai-receptionist-appointment-booking-agent
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m pytest -q
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Open http://127.0.0.1:8000 for the dashboard and /docs for interactive API documentation. Environment variables must be exported before starting; .env.example is a reference only.

## Architecture

![${title} architecture](docs/architecture.svg)

Browser → FastAPI → booking rules → SQLite unique slot constraint

## Scope

SQLite unique-slot constraint prevents concurrent double booking. Fixed synthetic slots and rule-based chat; no live LLM, Google Calendar, WhatsApp, reminders, rescheduling or customer authentication. Cancellation uses an unguessable bearer code. Local demo only.

Use synthetic data only. Browser interactions have not been independently tested. CI checks API behavior and HTTP serving. See [business case](docs/case-study.md).
