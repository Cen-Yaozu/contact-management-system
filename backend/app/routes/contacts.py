from app.routes import main_bp

@main_bp.route('/contacts')
def list_contacts():
    return "Contacts List"
