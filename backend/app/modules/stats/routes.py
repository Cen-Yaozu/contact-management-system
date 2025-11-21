from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.extensions import db
from app.modules.contacts.models import Contact
from app.modules.groups.models import ContactGroup
from sqlalchemy import func, extract, or_, and_
from datetime import datetime, timedelta

stats_bp = Blueprint('stats', __name__)

@stats_bp.route('/', methods=['GET'])
@jwt_required()
def get_stats():
    """获取所有统计数据"""
    user_id = get_jwt_identity()

    # 1. 总体统计
    total_contacts = Contact.query.filter_by(user_id=user_id).count()
    total_groups = ContactGroup.query.filter_by(user_id=user_id).count()

    # 2. 本周新增
    week_ago = datetime.now() - timedelta(days=7)
    contacts_this_week = Contact.query.filter(
        Contact.user_id == user_id,
        Contact.created_at >= week_ago
    ).count()

    # 3. 本月新增
    month_ago = datetime.now() - timedelta(days=30)
    contacts_this_month = Contact.query.filter(
        Contact.user_id == user_id,
        Contact.created_at >= month_ago
    ).count()

    # 4. 按分组统计
    group_stats = db.session.query(
        ContactGroup.name.label('group_name'),
        func.count(Contact.id).label('count')
    ).outerjoin(Contact, and_(
        Contact.group_id == ContactGroup.id,
        Contact.user_id == user_id
    )).filter(
        ContactGroup.user_id == user_id
    ).group_by(ContactGroup.id, ContactGroup.name).all()

    by_group = [{'group_name': name, 'count': count} for name, count in group_stats if count > 0]

    # 添加未分组的联系人
    ungrouped_count = Contact.query.filter_by(user_id=user_id, group_id=None).count()
    if ungrouped_count > 0:
        by_group.append({'group_name': '未分组', 'count': ungrouped_count})

    # 5. 按地区统计
    region_stats = db.session.query(
        Contact.region,
        func.count(Contact.id)
    ).filter(
        Contact.user_id == user_id
    ).group_by(Contact.region).all()

    by_region = []
    for region, count in region_stats:
        by_region.append({
            'region': region if region else '未知',
            'count': count
        })

    return jsonify({
        'total_contacts': total_contacts,
        'total_groups': total_groups,
        'contacts_this_week': contacts_this_week,
        'contacts_this_month': contacts_this_month,
        'by_group': by_group,
        'by_region': by_region
    })

@stats_bp.route('/dashboard', methods=['GET'])
@jwt_required()
def get_dashboard_stats():
    user_id = get_jwt_identity()
    
    # 1. Total Counts
    total_contacts = Contact.query.filter_by(user_id=user_id).count()
    total_groups = ContactGroup.query.filter_by(user_id=user_id).count()
    
    # 2. Recent Contacts (Last 5 added)
    recent_contacts = Contact.query.filter_by(user_id=user_id)\
        .order_by(Contact.created_at.desc())\
        .limit(5).all()
        
    recent_list = [{
        'id': c.id,
        'name': c.name,
        'phone': c.phone,
        'created_at': c.created_at.isoformat()
    } for c in recent_contacts]

    return jsonify({
        "total_contacts": total_contacts,
        "total_groups": total_groups,
        "recent_contacts": recent_list
    })

@stats_bp.route('/distribution', methods=['GET'])
@jwt_required()
def get_region_distribution():
    user_id = get_jwt_identity()
    
    # Group by region and count
    # SELECT region, COUNT(*) FROM contacts WHERE user_id=... GROUP BY region
    results = db.session.query(Contact.region, func.count(Contact.id))\
        .filter(Contact.user_id == user_id)\
        .group_by(Contact.region).all()
        
    # Format for frontend charts (e.g., ECharts or Chart.js)
    distribution = []
    for region, count in results:
        if region: # Filter out empty regions if necessary, or label them 'Unknown'
            distribution.append({"name": region, "value": count})
        else:
            distribution.append({"name": "未分类", "value": count})
            
    return jsonify(distribution)

@stats_bp.route('/birthdays', methods=['GET'])
@jwt_required()
def get_upcoming_birthdays():
    """获取即将到来的生日提醒"""
    user_id = get_jwt_identity()

    # 获取天数参数，默认30天
    days = request.args.get('days', 30, type=int)

    # 获取今天的日期
    today = datetime.now().date()

    # 查询有生日信息的联系人
    contacts = Contact.query.filter(
        Contact.user_id == user_id,
        Contact.birthday.isnot(None)
    ).all()

    # 计算即将到来的生日
    upcoming_birthdays = []
    for contact in contacts:
        if contact.birthday:
            # 计算今年的生日
            birthday_this_year = contact.birthday.replace(year=today.year)

            # 如果今年生日已过，计算明年的
            if birthday_this_year < today:
                birthday_this_year = contact.birthday.replace(year=today.year + 1)

            # 计算距离生日的天数
            days_until = (birthday_this_year - today).days

            # 如果在指定天数内
            if 0 <= days_until <= days:
                upcoming_birthdays.append({
                    'id': contact.id,
                    'name': contact.name,
                    'phone': contact.phone,
                    'birthday': contact.birthday.isoformat(),
                    'days_until': days_until,
                    'age': today.year - contact.birthday.year if birthday_this_year >= today else today.year - contact.birthday.year + 1
                })

    # 按距离生日天数排序
    upcoming_birthdays.sort(key=lambda x: x['days_until'])

    return jsonify(upcoming_birthdays)
