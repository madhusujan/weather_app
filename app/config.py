import os

def build_db_url() -> str:
    url = os.getenv("DATABASE_URL")
    if url:
        return url
    user = os.getenv("POSTGRES_USER", "mpaudel")
    pwd = os.getenv("POSTGRES_PASSWORD", "password")
    host = os.getenv("POSTGRES_HOST", "localhost")
    port = os.getenv("POSTGRES_PORT", "5432")
    db   = os.getenv("POSTGRES_DB", "api_exercise")
    return f"postgresql+psycopg2://{user}:{pwd}@{host}:{port}/{db}"

class Config:
    SQLALCHEMY_DATABASE_URI = build_db_url()
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JSON_SORT_KEYS = False
    API_KEY = os.getenv("API_KEY", "")
    WEBHOOK_SECRET = os.getenv("WEBHOOK_SECRET", "")
    PORT = int(os.getenv("PORT", "8000"))
