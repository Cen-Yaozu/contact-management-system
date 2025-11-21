"""
操作日志装饰器
"""
from functools import wraps
from flask import request, g
import json
from .models import OperationLog
from app.extensions import db


def log_operation(operation_type, details_extractor=None):
    """
    操作日志装饰器

    Args:
        operation_type: 操作类型,如 'contact.create', 'auth.login'
        details_extractor: 可选的细节提取函数,接收 (request, result) 参数

    Example:
        @log_operation('contact.create', lambda req, res: {'contact_id': res.id})
        def create_contact():
            ...
    """
    def decorator(f):
        @wraps(f)
        def wrapper(*args, **kwargs):
            # 执行原函数
            result = f(*args, **kwargs)

            # 尝试记录日志
            try:
                user_id = g.current_user.id if hasattr(g, 'current_user') else None
                username = g.current_user.username if hasattr(g, 'current_user') else 'anonymous'

                # 提取详情
                details = {}
                if details_extractor and callable(details_extractor):
                    try:
                        details = details_extractor(request, result)
                    except Exception as e:
                        details = {'extractor_error': str(e)}

                # 创建日志记录
                log = OperationLog(
                    user_id=user_id,
                    username=username,
                    operation_type=operation_type,
                    details=json.dumps(details, ensure_ascii=False) if details else None,
                    ip_address=request.remote_addr
                )
                db.session.add(log)
                db.session.commit()

            except Exception as e:
                # 日志记录失败不应影响业务流程
                print(f"Failed to log operation '{operation_type}': {e}")
                db.session.rollback()

            return result
        return wrapper
    return decorator
