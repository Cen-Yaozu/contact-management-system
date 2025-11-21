"""
数据备份服务
"""
import json
from datetime import datetime, date
from app.modules.contacts.models import Contact
from app.modules.groups.models import ContactGroup
from app.modules.auth.models import User
from app.modules.logs.models import OperationLog
from .models import SystemSetting


def backup_to_json():
    """
    将数据库导出为 JSON 格式

    Returns:
        tuple: (json_string, filename)
    """
    backup_data = {
        'backup_time': datetime.utcnow().isoformat(),
        'version': '1.0',
        'format': 'json',
        'tables': {}
    }

    # 定义要备份的模型列表
    models = [
        User,
        Contact,
        ContactGroup,
        OperationLog,
        SystemSetting
    ]

    # 导出每个模型的数据
    for model in models:
        table_name = model.__tablename__
        records = model.query.all()

        # 将每条记录转换为字典
        backup_data['tables'][table_name] = []
        for record in records:
            record_dict = {}
            for column in model.__table__.columns:
                value = getattr(record, column.name)
                # 转换日期时间为 ISO 格式字符串
                if isinstance(value, (datetime, date)):
                    value = value.isoformat()
                record_dict[column.name] = value

            backup_data['tables'][table_name].append(record_dict)

    # 生成 JSON 字符串
    json_str = json.dumps(backup_data, ensure_ascii=False, indent=2)

    # 生成文件名
    filename = f"backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"

    return json_str, filename


def get_backup_stats():
    """
    获取备份统计信息

    Returns:
        dict: 各表记录数统计
    """
    stats = {
        'users': User.query.count(),
        'contacts': Contact.query.count(),
        'contact_groups': ContactGroup.query.count(),
        'operation_logs': OperationLog.query.count(),
        'system_settings': SystemSetting.query.count(),
    }

    stats['total_records'] = sum(stats.values())
    return stats
