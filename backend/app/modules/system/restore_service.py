"""
数据恢复服务
"""
import json
from datetime import datetime
from app.extensions import db
from app.modules.contacts.models import Contact
from app.modules.groups.models import ContactGroup
from app.modules.auth.models import User
from app.modules.logs.models import OperationLog
from .models import SystemSetting


def restore_from_json(json_data, mode='merge'):
    """
    从 JSON 数据恢复数据库

    Args:
        json_data: JSON 字符串或字典
        mode: 恢复模式 - 'overwrite' 覆盖, 'merge' 合并

    Returns:
        dict: 恢复结果统计
    """
    # 解析 JSON 数据
    if isinstance(json_data, str):
        try:
            backup_data = json.loads(json_data)
        except json.JSONDecodeError as e:
            raise ValueError(f"JSON 格式错误: {str(e)}")
    else:
        backup_data = json_data

    # 验证备份数据格式
    if 'tables' not in backup_data:
        raise ValueError("无效的备份文件格式: 缺少 tables 字段")

    # 模型映射
    model_map = {
        'users': User,
        'contacts': Contact,
        'contact_groups': ContactGroup,
        'operation_logs': OperationLog,
        'system_settings': SystemSetting
    }

    # 恢复顺序(考虑外键依赖)
    restore_order = ['users', 'contact_groups', 'contacts', 'operation_logs', 'system_settings']

    result = {
        'success': True,
        'details': {
            'success_count': 0,
            'fail_count': 0,
            'errors': []
        }
    }

    try:
        # 如果是覆盖模式,先清空表
        if mode == 'overwrite':
            for table_name in reversed(restore_order):
                if table_name in model_map:
                    model = model_map[table_name]
                    model.query.delete()

        # 按顺序恢复每个表
        for table_name in restore_order:
            if table_name not in backup_data['tables']:
                continue

            model = model_map.get(table_name)
            if not model:
                continue

            records = backup_data['tables'][table_name]

            for record_data in records:
                try:
                    # 处理日期时间字段
                    for key, value in record_data.items():
                        if value and isinstance(value, str):
                            # 尝试解析 ISO 格式日期时间
                            if 'T' in value or '-' in value:
                                try:
                                    record_data[key] = datetime.fromisoformat(value.replace('Z', '+00:00'))
                                except (ValueError, AttributeError):
                                    pass

                    # 在合并模式下,检查记录是否已存在
                    if mode == 'merge':
                        existing = model.query.get(record_data.get('id'))
                        if existing:
                            # 更新现有记录
                            for key, value in record_data.items():
                                if key != 'id':
                                    setattr(existing, key, value)
                        else:
                            # 创建新记录
                            new_record = model(**record_data)
                            db.session.add(new_record)
                    else:
                        # 覆盖模式直接创建
                        new_record = model(**record_data)
                        db.session.add(new_record)

                    result['details']['success_count'] += 1

                except Exception as e:
                    result['details']['fail_count'] += 1
                    result['details']['errors'].append(f"{table_name}: {str(e)}")

        # 提交事务
        db.session.commit()

    except Exception as e:
        # 回滚所有更改
        db.session.rollback()
        result['success'] = False
        result['details']['errors'].append(f"事务失败: {str(e)}")
        raise

    return result


def validate_backup_file(file_content):
    """
    验证备份文件格式

    Args:
        file_content: 文件内容

    Returns:
        dict: 验证结果
    """
    try:
        # 尝试解析 JSON
        data = json.loads(file_content)

        # 检查必需字段
        if 'tables' not in data:
            return {
                'valid': False,
                'message': '备份文件格式错误: 缺少 tables 字段'
            }

        if 'version' not in data:
            return {
                'valid': False,
                'message': '备份文件格式错误: 缺少 version 字段'
            }

        # 统计记录数
        total_records = sum(len(records) for records in data['tables'].values())

        return {
            'valid': True,
            'message': '备份文件格式正确',
            'backup_time': data.get('backup_time'),
            'version': data.get('version'),
            'tables': list(data['tables'].keys()),
            'total_records': total_records
        }

    except json.JSONDecodeError as e:
        return {
            'valid': False,
            'message': f'JSON 解析错误: {str(e)}'
        }
    except Exception as e:
        return {
            'valid': False,
            'message': f'验证失败: {str(e)}'
        }
