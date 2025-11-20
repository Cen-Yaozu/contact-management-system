from app.extensions import ma
from app.modules.contacts.models import Contact

class ContactSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Contact
        load_instance = True
        include_fk = True # Include foreign keys like group_id
        exclude = ('user_id',) # user_id从JWT获取，不在请求中

contact_schema = ContactSchema()
contacts_schema = ContactSchema(many=True)
