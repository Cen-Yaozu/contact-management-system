from app.routes import main_bp

@main_bp.route('/login')
def login():
    return "Login Page"
