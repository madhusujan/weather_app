from flask import Flask
from dotenv import load_dotenv
from .extensions import db, migrate
from .routes import register_routes

def create_app() -> Flask:
    load_dotenv()

    from .config import Config
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    migrate.init_app(app, db)

    with app.app_context():
        db.create_all()

    register_routes(app)
    return app
