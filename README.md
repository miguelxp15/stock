# Supply Chain Inventory Intelligence Platform

This repository contains a scaffold for the Supply Chain Inventory Intelligence Platform (Stock Intelligence module).

Instructions (backend):

1. Create virtualenv and install dependencies:

   python -m venv .venv
   source .venv/bin/activate
   pip install -r backend/requirements.txt

2. Run backend:

   uvicorn app.main:app --reload --port 8000

Frontend scaffold is planned under /frontend. For now the backend exposes the API endpoints described in the project specification and loads sample data from sample_data/inventory_sample.csv
