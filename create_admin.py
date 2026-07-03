import os
from app import create_app
from extensions import db
from models import User

app = create_app()
with app.app_context():
    # Make sure the database folder exists
    os.makedirs('instance', exist_ok=True)
    
    # Create the database tables
    db.create_all()
    
    # Create your admin account if it doesn't exist yet
    if not User.query.filter_by(username='admin').first():
        admin = User(username='admin', role='admin')
        admin.set_password('Bethlehem2026!') # This sets your password
        db.session.add(admin)
        db.session.commit()
        print("Success! Your account is ready.")
        print("Username: admin")
        print("Password: Bethlehem2026!")
    else:
        print("Account already exists.")

