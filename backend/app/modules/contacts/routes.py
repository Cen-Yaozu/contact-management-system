from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.extensions import db
from app.modules.contacts.models import Contact
from app.modules.contacts.schemas import contact_schema, contacts_schema
from sqlalchemy import or_

contacts_bp = Blueprint('contacts', __name__)

@contacts_bp.route('/', methods=['GET'])
@jwt_required()
def get_contacts():
    user_id = get_jwt_identity()
    
    # Search parameters
    query = request.args.get('q')
    group_id = request.args.get('group_id')
    
    sql_query = Contact.query.filter_by(user_id=user_id)
    
    if query:
        search = f"%{query}%"
        sql_query = sql_query.filter(
            or_(
                Contact.name.like(search),
                Contact.phone.like(search),
                Contact.email.like(search)
            )
        )
    
    if group_id:
        sql_query = sql_query.filter_by(group_id=group_id)
        
    contacts = sql_query.order_by(Contact.created_at.desc()).all()
    return contacts_schema.jsonify(contacts)

@contacts_bp.route('/', methods=['POST'])
@jwt_required()
def create_contact():
    user_id = get_jwt_identity()
    data = request.get_json()
    
    # Validate data
    errors = contact_schema.validate(data)
    if errors:
        return jsonify(errors), 400
        
    new_contact = Contact(user_id=user_id, **data)
    
    try:
        db.session.add(new_contact)
        db.session.commit()
        return contact_schema.jsonify(new_contact), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({"msg": str(e)}), 500

@contacts_bp.route('/<int:id>', methods=['GET'])
@jwt_required()
def get_contact(id):
    user_id = get_jwt_identity()
    contact = Contact.query.filter_by(id=id, user_id=user_id).first_or_404()
    return contact_schema.jsonify(contact)

@contacts_bp.route('/<int:id>', methods=['PUT'])
@jwt_required()
def update_contact(id):
    user_id = get_jwt_identity()
    contact = Contact.query.filter_by(id=id, user_id=user_id).first_or_404()
    data = request.get_json()
    
    for key, value in data.items():
        if hasattr(contact, key):
            setattr(contact, key, value)
            
    try:
        db.session.commit()
        return contact_schema.jsonify(contact)
    except Exception as e:
        db.session.rollback()
        return jsonify({"msg": str(e)}), 500

@contacts_bp.route('/<int:id>', methods=['DELETE'])
@jwt_required()
def delete_contact(id):
    user_id = get_jwt_identity()
    contact = Contact.query.filter_by(id=id, user_id=user_id).first_or_404()
    
    try:
        db.session.delete(contact)
        db.session.commit()
        return jsonify({"msg": "Contact deleted"}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"msg": str(e)}), 500
