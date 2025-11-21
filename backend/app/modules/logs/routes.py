"""
操作日志路由
"""
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from datetime import datetime
from .models import OperationLog
from app.modules.auth.decorators import admin_required

logs_bp = Blueprint('logs', __name__, url_prefix='/api/logs')


@logs_bp.route('/', methods=['GET'])
@jwt_required()
@admin_required()
def get_logs():
    """
    获取操作日志列表
    支持按操作类型、用户名、时间范围筛选和分页
    """
    # 获取查询参数
    operation_type = request.args.get('operation_type')
    username = request.args.get('username')
    start_date = request.args.get('start_date')
    end_date = request.args.get('end_date')
    page = int(request.args.get('page', 1))
    page_size = int(request.args.get('page_size', 100))

    # 验证分页参数
    if page < 1:
        page = 1
    if page_size < 10 or page_size > 500:
        page_size = 100

    # 构建查询
    query = OperationLog.query

    # 应用筛选条件
    if operation_type:
        query = query.filter(OperationLog.operation_type == operation_type)

    if username:
        query = query.filter(OperationLog.username == username)

    if start_date:
        try:
            start_dt = datetime.fromisoformat(start_date.replace('Z', '+00:00'))
            query = query.filter(OperationLog.created_at >= start_dt)
        except ValueError:
            return jsonify({'message': '开始日期格式错误'}), 400

    if end_date:
        try:
            end_dt = datetime.fromisoformat(end_date.replace('Z', '+00:00'))
            query = query.filter(OperationLog.created_at <= end_dt)
        except ValueError:
            return jsonify({'message': '结束日期格式错误'}), 400

    # 排序和分页
    query = query.order_by(OperationLog.created_at.desc())
    pagination = query.paginate(page=page, per_page=page_size, error_out=False)

    return jsonify({
        'total': pagination.total,
        'page': page,
        'page_size': page_size,
        'logs': [log.to_dict() for log in pagination.items]
    }), 200
