from app.routes import main_bp

@main_bp.route('/groups')
def list_groups():
    return "Groups List"
