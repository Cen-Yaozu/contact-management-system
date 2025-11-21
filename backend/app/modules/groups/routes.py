from flask import Blueprint, request, jsonify, g
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.extensions import db
from app.modules.groups.models import ContactGroup
from app.modules.groups.schemas import group_schema, groups_schema
from app.modules.auth.models import User
from app.modules.logs.decorators import log_operation

groups_bp = Blueprint('groups', __name__)

@groups_bp.route('/', methods=['GET'])
@jwt_required()
def get_groups():
    user_id = get_jwt_identity()
    groups = ContactGroup.query.filter_by(user_id=user_id).all()
    return groups_schema.jsonify(groups)

@groups_bp.route('/', methods=['POST'])
@jwt_required()
@log_operation('group.create', lambda req, res: {
    'group_id': res[0].json.get('id'),
    'name': req.get_json().get('name')
})
def create_group():
    user_id = get_jwt_identity()
    data = request.get_json()

    # 设置当前用户用于日志记录
    g.current_user = User.query.get(user_id)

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
@log_operation('group.update', lambda req, res: {
    'group_id': req.view_args.get('id'),
    'updated_fields': list(req.get_json().keys())
})
def update_group(id):
    user_id = get_jwt_identity()
    group = ContactGroup.query.filter_by(id=id, user_id=user_id).first_or_404()
    data = request.get_json()

    # 设置当前用户用于日志记录
    g.current_user = User.query.get(user_id)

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
@log_operation('group.delete', lambda req, res: {
    'group_id': req.view_args.get('id')
})
def delete_group(id):
    user_id = get_jwt_identity()
    group = ContactGroup.query.filter_by(id=id, user_id=user_id).first_or_404()

    # 设置当前用户用于日志记录
    g.current_user = User.query.get(user_id)

    try:
        db.session.delete(group)
        db.session.commit()
        return jsonify({"msg": "Group deleted"}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"msg": str(e)}), 500
