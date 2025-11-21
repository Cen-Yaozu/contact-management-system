from flask import Blueprint, request, jsonify, g
from app.extensions import db, jwt
from app.modules.auth.models import User
from app.modules.auth.schemas import user_schema
from flask_jwt_extended import create_access_token
from sqlalchemy.exc import IntegrityError
from app.modules.logs.decorators import log_operation

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['POST'])
@log_operation('auth.register', lambda req, res: {'username': req.get_json().get('username')})
def register():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify({"msg": "Username and password required"}), 400

    if User.query.filter_by(username=username).first():
        return jsonify({"msg": "Username already exists"}), 400

    new_user = User(username=username)
    new_user.set_password(password)

    try:
        db.session.add(new_user)
        db.session.commit()
        # 设置 g.current_user 以便日志装饰器记录
        g.current_user = new_user
        return user_schema.jsonify(new_user), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({"msg": str(e)}), 500

@auth_bp.route('/login', methods=['POST'])
@log_operation('auth.login', lambda req, res: {'username': req.get_json().get('username')})
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    user = User.query.filter_by(username=username).first()

    if user and user.check_password(password):
        # 设置 g.current_user 以便日志装饰器记录
        g.current_user = user
        access_token = create_access_token(identity=user.id)
        return jsonify(access_token=access_token, user=user_schema.dump(user)), 200

    return jsonify({"msg": "Invalid credentials"}), 401
