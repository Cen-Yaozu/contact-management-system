"""
系统管理路由
"""
from flask import Blueprint, request, jsonify, send_file, g
from flask_jwt_extended import jwt_required, get_jwt_identity
from werkzeug.utils import secure_filename
import os
from .models import SystemSetting
from app.modules.auth.decorators import admin_required
from app.modules.auth.models import User
from app.modules.logs.decorators import log_operation
from app.extensions import db

system_bp = Blueprint('system', __name__, url_prefix='/api/system')


@system_bp.route('/settings/public', methods=['GET'])
def get_public_settings():
    """获取公开的系统设置（不需要认证）"""
    # 只返回可以公开的设置
    public_keys = ['system_name', 'page_size']
    settings = SystemSetting.query.filter(SystemSetting.key.in_(public_keys)).all()
    return jsonify([setting.to_dict() for setting in settings]), 200


@system_bp.route('/settings', methods=['GET'])
@jwt_required()
@admin_required()
def get_settings():
    """获取所有系统设置"""
    settings = SystemSetting.query.all()
    return jsonify([setting.to_dict() for setting in settings]), 200


@system_bp.route('/settings', methods=['PUT'])
@jwt_required()
@admin_required()
def update_settings():
    """批量更新系统设置"""
    data = request.get_json()
    if not data or 'settings' not in data:
        return jsonify({'message': '请提供 settings 数组'}), 400

    current_user_id = get_jwt_identity()
    updated_settings = []

    try:
        for item in data['settings']:
            if 'key' not in item or 'value' not in item:
                return jsonify({'message': '每个设置必须包含 key 和 value'}), 400

            key = item['key']
            value = item['value']

            # 验证特定设置的值
            if key == 'page_size':
                try:
                    page_size_val = int(value)
                    if page_size_val < 10 or page_size_val > 500:
                        return jsonify({'message': 'page_size 必须是 10-500 之间的整数'}), 400
                except ValueError:
                    return jsonify({'message': 'page_size 必须是整数'}), 400

            elif key == 'log_retention_days':
                try:
                    days = int(value)
                    if days < 1 or days > 365:
                        return jsonify({'message': 'log_retention_days 必须是 1-365 之间的整数'}), 400
                except ValueError:
                    return jsonify({'message': 'log_retention_days 必须是整数'}), 400

            elif key == 'system_name':
                if len(value) > 100:
                    return jsonify({'message': 'system_name 长度不能超过 100 字符'}), 400

            # 更新或创建设置
            setting = SystemSetting.set_value(key, value, current_user_id)
            updated_settings.append(setting.to_dict())

        return jsonify({
            'message': '系统设置已更新',
            'updated': updated_settings
        }), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({'message': f'更新失败: {str(e)}'}), 500


@system_bp.route('/backup', methods=['POST'])
@jwt_required()
@admin_required()
@log_operation('system.backup', lambda req, res: {
    'format': (req.get_json() or {}).get('format', 'json'),
    'file_size': res[0].json.get('file_size', 0) if res[0].status_code == 200 else 0
})
def backup_data():
    """
    执行数据备份
    """
    from .backup_service import backup_to_json, get_backup_stats

    # 设置当前用户用于日志记录
    user_id = get_jwt_identity()
    g.current_user = User.query.get(user_id)

    data = request.get_json() or {}
    backup_format = data.get('format', 'json')

    if backup_format not in ['json', 'sql']:
        return jsonify({'message': '备份格式必须是 json 或 sql'}), 400

    try:
        if backup_format == 'json':
            # 执行 JSON 备份
            json_content, filename = backup_to_json()

            # 获取统计信息
            stats = get_backup_stats()

            return jsonify({
                'message': '备份成功',
                'filename': filename,
                'file_size': len(json_content.encode('utf-8')),
                'stats': stats,
                'content': json_content  # 直接返回内容供前端下载
            }), 200

        else:
            # SQL 备份暂未实现
            return jsonify({'message': 'SQL 备份功能即将推出'}), 501

    except Exception as e:
        return jsonify({'message': f'备份失败: {str(e)}'}), 500


@system_bp.route('/restore', methods=['POST'])
@jwt_required()
@admin_required()
@log_operation('system.restore', lambda req, res: {
    'mode': req.form.get('mode', 'merge'),
    'filename': req.files.get('file').filename if 'file' in req.files else 'unknown',
    'success': res[0].json.get('success', False) if hasattr(res[0], 'json') else False
})
def restore_data():
    """
    执行数据恢复
    """
    from .restore_service import restore_from_json, validate_backup_file

    # 设置当前用户用于日志记录
    user_id = get_jwt_identity()
    g.current_user = User.query.get(user_id)

    # 检查是否有上传文件
    if 'file' not in request.files:
        return jsonify({'message': '请上传备份文件'}), 400

    file = request.files['file']
    mode = request.form.get('mode', 'merge')

    if mode not in ['overwrite', 'merge']:
        return jsonify({'message': '恢复模式必须是 overwrite 或 merge'}), 400

    if file.filename == '':
        return jsonify({'message': '文件名为空'}), 400

    try:
        # 读取文件内容
        file_content = file.read().decode('utf-8')

        # 验证备份文件
        validation = validate_backup_file(file_content)
        if not validation['valid']:
            return jsonify({'message': validation['message']}), 400

        # 执行恢复
        result = restore_from_json(file_content, mode)

        if result['success']:
            return jsonify({
                'success': True,
                'message': '恢复成功',
                'details': result['details']
            }), 200
        else:
            return jsonify({
                'success': False,
                'message': '恢复失败',
                'details': result['details']
            }), 500

    except ValueError as e:
        return jsonify({'message': str(e)}), 400
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'success': False,
            'message': f'恢复失败: {str(e)}',
            'details': {}
        }), 500
