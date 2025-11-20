from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.extensions import db
from app.modules.groups.models import ContactGroup
from app.modules.groups.schemas import group_schema, groups_schema

groups_bp = Blueprint('groups', __name__)

@groups_bp.route('/', methods=['GET'])
@jwt_required()
def get_groups():
    user_id = get_jwt_identity()
    groups = ContactGroup.query.filter_by(user_id=user_id).all()
    return groups_schema.jsonify(groups)

@groups_bp.route('/', methods=['POST'])
@jwt_required()
def create_group():
    user_id = get_jwt_identity()
    data = request.get_json()
    
    # Validate data
    errors = group_schema.validate(data)
    if errors:
        return jsonify(errors), 400
        
    new_group = ContactGroup(user_id=user_id, **data)
    
    try:
        db.session.add(new_group)
        db.session.commit()
        return group_schema.jsonify(new_group), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({"msg": str(e)}), 500

@groups_bp.route('/<int:id>', methods=['PUT'])
@jwt_required()
def update_group(id):
    user_id = get_jwt_identity()
    group = ContactGroup.query.filter_by(id=id, user_id=user_id).first_or_404()
    data = request.get_json()
    
    if 'name' in data:
        group.name = data['name']
    if 'description' in data:
        group.description = data['description']
            
    try:
        db.session.commit()
        return group_schema.jsonify(group)
    except Exception as e:
        db.session.rollback()
        return jsonify({"msg": str(e)}), 500

@groups_bp.route('/<int:id>', methods=['DELETE'])
@jwt_required()
def delete_group(id):
    user_id = get_jwt_identity()
    group = ContactGroup.query.filter_by(id=id, user_id=user_id).first_or_404()
    
    try:
        db.session.delete(group)
        db.session.commit()
        return jsonify({"msg": "Group deleted"}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"msg": str(e)}), 500
