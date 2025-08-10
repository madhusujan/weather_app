import sys
from app import create_app
from app.extensions import db
from app.services import read_csv
# from app.models import Business  # import after you define models

app = create_app()

with app.app_context():
    if len(sys.argv) < 2:
        print("Usage: python ingest.py path/to/data.csv")
        sys.exit(1)
    path = sys.argv[1]
    rows = read_csv(path)
    print(f"Read {len(rows)} rows from {path}")
    # TODO: map rows to models and insert
