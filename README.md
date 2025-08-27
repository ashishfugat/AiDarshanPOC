# Darshan AI — Demo (Crowd-Aware Slot Recommendation)

## Overview
Darshan AI demo recommends temple slots to devotees by matching their preferences to slot features and adjusting recommendations based on crowd levels. This POC uses TF-IDF semantic similarity (no cloud AI required) and a crowd simulator to demonstrate dynamic recommendations.

## Files
- `app.py`        — Streamlit app (UI + crowd sliders)
- `data.py`       — Dummy devotees and temple slots (with Crowd %)
- `matcher.py`    — Matching logic (TF-IDF similarity + crowd adjustment)
- `requirements.txt`

## Setup & Run (local)
1. Create & activate virtual environment:
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS/Linux
   source venv/bin/activate
