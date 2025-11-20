from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.extensions import db
from app.modules.contacts.models import Contact
from app.modules.groups.models import ContactGroup
from sqlalchemy import func

stats_bp = Blueprint('stats', __name__)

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
