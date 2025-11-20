from app.routes import main_bp

@main_bp.route('/stats')
def show_stats():
    return "Statistics Page"
