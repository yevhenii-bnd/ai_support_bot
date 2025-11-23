from flask import Flask
from .extensions import db
from .routes.webhook import telegram_bp
from .routes import main_bp, telegram_bp

def create_app():
    """
    Application factory function.
    Creates and configures the Flask application instance.
    """
    app = Flask(__name__)

    # Database configuration (temporary SQLite, easy for development)
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///ap.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    # Initialize database with the app
    db.init_app(app)

    # Register routes using blueprint
    from .routes import main_bp
    app.register_blueprint(main_bp)
    app.register_blueprint(telegram_bp)

    return app
