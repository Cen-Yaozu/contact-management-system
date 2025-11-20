from app.extensions import db
from datetime import datetime

class ContactGroup(db.Model):
    __tablename__ = 'contact_groups'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    name = db.Column(db.String(50), nullable=False)
    description = db.Column(db.String(255))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationship to Contacts
    contacts = db.relationship('Contact', backref='group', lazy=True)
