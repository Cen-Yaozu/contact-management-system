from flask import Blueprint, request, jsonify, send_file, make_response, g
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.extensions import db
from app.modules.contacts.models import Contact
from app.modules.contacts.schemas import contact_schema, contacts_schema
from app.modules.auth.models import User
from app.modules.logs.decorators import log_operation
from sqlalchemy import or_
import csv
import io
from datetime import datetime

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

    # Advanced Search Parameters
    name = request.args.get('name')
    phone = request.args.get('phone')
    email = request.args.get('email')
    region = request.args.get('region')
    address = request.args.get('address')

    if name:
        sql_query = sql_query.filter(Contact.name.like(f"%{name}%"))
    if phone:
        sql_query = sql_query.filter(Contact.phone.like(f"%{phone}%"))
    if email:
        sql_query = sql_query.filter(Contact.email.like(f"%{email}%"))
    if region:
        sql_query = sql_query.filter(Contact.region.like(f"%{region}%"))
    if address:
        sql_query = sql_query.filter(Contact.address.like(f"%{address}%"))
        
    contacts = sql_query.order_by(Contact.created_at.desc()).all()
    return contacts_schema.jsonify(contacts)

@contacts_bp.route('/', methods=['POST'])
@jwt_required()
@log_operation('contact.create', lambda req, res: {
    'contact_id': res[0].json.get('id'),
    'name': req.get_json().get('name'),
    'phone': req.get_json().get('phone')
})
def create_contact():
    user_id = get_jwt_identity()
    data = request.get_json()

    # 设置当前用户用于日志记录
    g.current_user = User.query.get(user_id)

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
@log_operation('contact.update', lambda req, res: {
    'contact_id': req.view_args.get('id'),
    'updated_fields': list(req.get_json().keys())
})
def update_contact(id):
    user_id = get_jwt_identity()
    contact = Contact.query.filter_by(id=id, user_id=user_id).first_or_404()
    data = request.get_json()

    # 设置当前用户用于日志记录
    g.current_user = User.query.get(user_id)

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
@log_operation('contact.delete', lambda req, res: {
    'contact_id': req.view_args.get('id')
})
def delete_contact(id):
    user_id = get_jwt_identity()
    contact = Contact.query.filter_by(id=id, user_id=user_id).first_or_404()

    # 设置当前用户用于日志记录
    g.current_user = User.query.get(user_id)

    # 保存联系人信息用于日志
    contact_name = contact.name

    try:
        db.session.delete(contact)
        db.session.commit()
        return jsonify({"msg": "Contact deleted"}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"msg": str(e)}), 500

@contacts_bp.route('/export', methods=['GET'])
@jwt_required()
def export_contacts():
    """导出联系人为CSV文件"""
    user_id = get_jwt_identity()

    # 获取所有联系人
    contacts = Contact.query.filter_by(user_id=user_id)\
        .order_by(Contact.created_at.desc()).all()

    # 创建CSV文件
    output = io.StringIO()
    writer = csv.writer(output)

    # 写入表头
    writer.writerow(['姓名', '电话', '邮箱', '地址', '地区', '生日', '分组ID', '创建时间'])

    # 写入数据
    for contact in contacts:
        writer.writerow([
            contact.name,
            contact.phone or '',
            contact.email or '',
            contact.address or '',
            contact.region or '',
            contact.birthday.isoformat() if contact.birthday else '',
            contact.group_id or '',
            contact.created_at.isoformat()
        ])

    # 创建响应
    output.seek(0)
    response = make_response(output.getvalue())
    response.headers['Content-Type'] = 'text/csv; charset=utf-8-sig'
    response.headers['Content-Disposition'] = f'attachment; filename=contacts_{datetime.now().strftime("%Y%m%d_%H%M%S")}.csv'

    return response

@contacts_bp.route('/import', methods=['POST'])
@jwt_required()
def import_contacts():
    """从CSV文件批量导入联系人"""
    user_id = get_jwt_identity()

    # 检查是否有文件
    if 'file' not in request.files:
        return jsonify({"msg": "No file provided"}), 400

    file = request.files['file']

    if file.filename == '':
        return jsonify({"msg": "No file selected"}), 400

    # 检查文件类型
    if not file.filename.endswith('.csv'):
        return jsonify({"msg": "Only CSV files are supported"}), 400

    try:
        # 读取CSV文件
        stream = io.StringIO(file.stream.read().decode("utf-8-sig"), newline=None)
        csv_reader = csv.DictReader(stream)

        imported_count = 0
        failed_count = 0
        errors = []

        for row_num, row in enumerate(csv_reader, start=2):
            try:
                # 准备联系人数据
                contact_data = {
                    'user_id': user_id,
                    'name': row.get('姓名', '').strip(),
                    'phone': row.get('电话', '').strip() or None,
                    'email': row.get('邮箱', '').strip() or None,
                    'address': row.get('地址', '').strip() or None,
                    'region': row.get('地区', '').strip() or None,
                    'group_id': int(row.get('分组ID', '').strip()) if row.get('分组ID', '').strip() else None
                }

                # 处理生日
                birthday_str = row.get('生日', '').strip()
                if birthday_str:
                    try:
                        contact_data['birthday'] = datetime.fromisoformat(birthday_str).date()
                    except:
                        contact_data['birthday'] = None

                # 验证必填字段
                if not contact_data['name']:
                    errors.append(f"第{row_num}行：姓名不能为空")
                    failed_count += 1
                    continue

                # 创建联系人
                new_contact = Contact(**contact_data)
                db.session.add(new_contact)
                imported_count += 1

            except Exception as e:
                errors.append(f"第{row_num}行：{str(e)}")
                failed_count += 1
                continue

        # 提交数据库
        db.session.commit()

        return jsonify({
            "msg": "Import completed",
            "success_count": imported_count,
            "error_count": failed_count,
            "errors": errors[:10]  # 最多返回前10个错误
        }), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({"msg": f"Import failed: {str(e)}"}), 500
