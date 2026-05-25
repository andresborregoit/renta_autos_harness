from flask import Flask

from app.controllers.car_controller import car_bp
from app.database.db import init_db


def create_app():
    app = Flask(
        __name__,
        template_folder="views",
        static_folder="static",
    )

    init_db()
    app.register_blueprint(car_bp)

    return app
