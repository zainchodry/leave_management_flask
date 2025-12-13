from flask import Flask
from app.models import User
from flask_login import current_user
import os
from app.extenshions import db, migrate, login_manager
from config import Config

def create_app():
    app = Flask(__name__, template_folder=os.path.abspath('templates'))
    app.config.from_object(Config)

    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    login_manager.login_view = "auth.login"

    # User loader for Flask-Login
    @login_manager.user_loader
    def user_loader(user_id):
        return User.query.get(int(user_id))

    # Inject current_user globally
    @app.context_processor
    def inject_user():
        return dict(current_user=current_user)

    # Register Blueprints
    from app.routes.auth import auth
    from app.routes.routes import main

    app.register_blueprint(auth)
    app.register_blueprint(main)

    # Create tables (development only)
    with app.app_context():
        db.create_all()

    return app
