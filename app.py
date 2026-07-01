from flask import Flask, render_template
from models import db, Article

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///news.db"

db.init_app(app)

with app.app_context():
    db.create_all()

@app.route("/")

def home():

    articles = Article.query.order_by(Article.id.desc()).all()

    return render_template(
        "index.html",
        articles=articles
    )

if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        debug=True
    )
