from extensions import db
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    role = db.Column(db.String(20), default='editor') 

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

# ==========================================
# KEEP YOUR EXISTING ARTICLE MODEL CODE HERE
# ==========================================

from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Article(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    summary = db.Column(db.Text)
    content = db.Column(db.Text)
    category = db.Column(db.String(100))
    image = db.Column(db.String(200))
    author = db.Column(db.String(100))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class News(db.Model):
 id=db.Column(db.Integer,primary_key=True)
 title=db.Column(db.String(200),nullable=False)
 category=db.Column(db.String(50))
 author=db.Column(db.String(100))
 content=db.Column(db.Text)
 created_at=db.Column(db.DateTime,default=db.func.now())
