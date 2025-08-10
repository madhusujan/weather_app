# Middesk API Exercise Boilerplate

What you get:

- Docker Postgres + pgAdmin (http://localhost:5050 user: admin@admin.com / pass: admin)
- Flask app skeleton (app package)
- Hello-world route
- CSV reader helper
- Jupyter notebook to inspect CSV & plan schema

## Quickstart

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip setuptools wheel
pip install -r requirements.txt
docker compose up -d
docker compose down           # to close the docker
python wsgi.py                # server on http://127.0.0.1:8000
```

## pgAdmin connect to DB

- Host: db (inside Compose) or localhost (from host)
- Port: 5432
- User: mpaudel
- Password: password
- DB: api_exercise

## Notebook

```bash
jupyter notebook notebooks/01_schema_and_ingest.ipynb
```

Use it to preview CSV with pandas and sketch your models in `app/models.py`.
