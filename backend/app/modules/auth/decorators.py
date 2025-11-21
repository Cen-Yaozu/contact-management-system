"""
认证和权限装饰器
"""
from functools import wraps
from flask import jsonify
from flask_jwt_extended import get_jwt_identity
from .models import User


def admin_required():
    """
    管理员权限装饰器
    要求当前用户具有管理员角色
    """
    def decorator(f):
        @wraps(f)
        def wrapper(*args, **kwargs):
            current_user_id = get_jwt_identity()
            user = User.query.get(current_user_id)

            if not user:
                return jsonify({'message': '用户不存在'}), 404

            if user.role != 'admin':
                return jsonify({'message': '权限不足,仅管理员可访问'}), 403

            return f(*args, **kwargs)
        return wrapper
    return decorator
