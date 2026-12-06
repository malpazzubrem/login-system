from flask import Blueprint,render_template,session,redirect,request
from models import Profile
from extensions import db,bcrypt

admin_bp = Blueprint("admin_page",__name__)

@admin_bp.route("/admin",methods=["GET","POST"])
def admin_panel():
    if not session.get("is_admin"):
        return redirect("/")
    profiles = Profile.query.all()
    print("admin accesing page")

    return render_template('admin_panel.html', profiles=profiles)

@admin_bp.route("/delete/<int:id>")
def delete(id):
    if not session.get("is_admin"):
        return redirect("/")
    data = db.session.get(Profile, id)
    db.session.delete(data)
    db.session.commit()
    return redirect("/admin")

@admin_bp.route("/edit/<int:id>",methods=["POST","GET"])
def edit(id):
    if not session.get("is_admin"):
        return redirect("/")
    data = db.session.get(Profile,id)
    if request.method=="POST":
        new_username = request.form["username"]
        new_password = request.form["password"]

        if not(new_username==""):
            data.username = new_username
        if not(new_password==""):
            hashed = bcrypt.generate_password_hash(new_password).decode('utf-8')
            data.password = hashed
        
        db.session.commit()

        return redirect("/admin")

    return render_template("editing_user.html")

@admin_bp.route("/delete/<int:id>")
def delete(id):
    if not session.get("is_admin"):
        return redirect("/")
    data = db.session.get(Profile, id)
    db.session.delete(data)
    db.session.commit()
    return redirect("/admin")