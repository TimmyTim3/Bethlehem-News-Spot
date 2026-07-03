from flask import Blueprint,render_template,request,redirect,url_for
from models import db,News
admin=Blueprint("admin",__name__,url_prefix="/admin")
@admin.route("/")
def dashboard(): return render_template("admin.html",articles=News.query.all())
@admin.route("/add",methods=["GET","POST"])
def add():
    if request.method=="POST":
        n=News(title=request.form["title"],category=request.form["category"],author=request.form["author"],content=request.form["content"])
        db.session.add(n);db.session.commit()
        return redirect(url_for("home.index"))
    return render_template("add_news.html")
