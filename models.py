from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Article(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    title = db.Column(db.String(200), nullable=False)

    summary = db.Column(db.Text)

    content = db.Column(db.Text)

    category = db.Column(db.String(80))

    image = db.Column(db.String(200))

    published = db.Column(db.DateTime)

    author = db.Column(db.String(100))
