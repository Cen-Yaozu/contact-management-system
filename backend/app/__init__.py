from flask import Flask
from config import Config
from app.extensions import db, jwt, ma, cors

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Initialize extensions
    db.init_app(app)
    jwt.init_app(app)
    ma.init_app(app)
    cors.init_app(app)

    # Register Blueprints (Modules)
    from app.modules.auth.routes import auth_bp
    from app.modules.contacts.routes import contacts_bp
    from app.modules.groups.routes import groups_bp
    from app.modules.stats.routes import stats_bp

    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(contacts_bp, url_prefix='/api/contacts')
    app.register_blueprint(groups_bp, url_prefix='/api/groups')
    app.register_blueprint(stats_bp, url_prefix='/api/stats')

    return app
