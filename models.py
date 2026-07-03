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
