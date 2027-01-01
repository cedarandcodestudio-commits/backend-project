from dotenv import load_dotenv

load_dotenv()

from flask import Flask
from app.auth import auth_bp
from app.extensions import db, migrate
from config import config_by_name


def create_app(config_name="development"):
    app = Flask(__name__)
    app.config["CONFIG_NAME"] = config_name
    app.config.from_object(config_by_name[config_name])

    db.init_app(app)
    migrate.init_app(app, db)

    from app.health import health_bp
    from app.main import main_bp
    from app import models

    app.register_blueprint(main_bp)
    app.register_blueprint(health_bp)
    app.register_blueprint(auth_bp)
    return app