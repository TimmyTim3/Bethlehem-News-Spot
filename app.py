from flask import Flask, render_template
from extensions import db, login_manager
from models import User
from routes.admin import admin_bp

def create_app():
    app = Flask(__name__)
    
    app.config['SECRET_KEY'] = 'bethlehem-newsroom-secure-key-2026'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db' 
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    db.init_app(app)
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    # This connects your admin backend pages
    app.register_blueprint(admin_bp)
    
    # NEW: The main public homepage link for your client demo
    @app.route('/')
    def home():
        return render_template('index.html')
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)

