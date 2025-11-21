from app.extensions import ma
from app.modules.groups.models import ContactGroup
from marshmallow import fields

class ContactGroupSchema(ma.SQLAlchemyAutoSchema):
    contact_count = fields.Method("get_contact_count")

    class Meta:
        model = ContactGroup
        load_instance = True
        exclude = ('user_id',)

    def get_contact_count(self, obj):
        """获取该分组下的联系人数量"""
        return len(obj.contacts) if obj.contacts else 0

group_schema = ContactGroupSchema()
groups_schema = ContactGroupSchema(many=True)
