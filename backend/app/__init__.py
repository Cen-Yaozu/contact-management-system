from flask import Flask, request, jsonify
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

    # 处理 OPTIONS 预检请求，避免被 JWT 拦截
    @app.before_request
    def handle_preflight():
        if request.method == "OPTIONS":
            response = jsonify({'status': 'ok'})
            response.headers.add('Access-Control-Allow-Origin', '*')
            response.headers.add('Access-Control-Allow-Headers', 'Content-Type,Authorization')
            response.headers.add('Access-Control-Allow-Methods', 'GET,POST,PUT,DELETE,OPTIONS')
            response.headers.add('Access-Control-Allow-Credentials', 'true')
            return response, 200

    # Register Blueprints (Modules)
    from app.modules.auth.routes import auth_bp
    from app.modules.contacts.routes import contacts_bp
    from app.modules.groups.routes import groups_bp
    from app.modules.stats.routes import stats_bp
    from app.modules.logs.routes import logs_bp
    from app.modules.system.routes import system_bp

    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(contacts_bp, url_prefix='/api/contacts')
    app.register_blueprint(groups_bp, url_prefix='/api/groups')
    app.register_blueprint(stats_bp, url_prefix='/api/stats')
    app.register_blueprint(logs_bp)
    app.register_blueprint(system_bp)

    return app
