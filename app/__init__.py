from flask import Flask

from .models import init_db
from .auth import auth_bp
from .catalog import catalog_bp


def create_app():
    app = Flask(__name__)
    app.config["DATABASE"] = "library.db"
    init_db(app.config["DATABASE"])
    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(catalog_bp, url_prefix="/books")
    return app
