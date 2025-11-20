from app.extensions import ma
from app.modules.groups.models import ContactGroup

class ContactGroupSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = ContactGroup
        load_instance = True
        exclude = ('user_id',)

group_schema = ContactGroupSchema()
groups_schema = ContactGroupSchema(many=True)
