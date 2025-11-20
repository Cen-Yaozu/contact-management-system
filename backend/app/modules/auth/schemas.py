from app.extensions import ma
from app.modules.auth.models import User

class UserSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = User
        load_instance = True
        exclude = ("password_hash",) # Don't expose password hash

user_schema = UserSchema()
