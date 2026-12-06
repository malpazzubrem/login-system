from flask import blueprints,session,redirect,render_template
from models import Profile

user_bp = blueprints("user_bp",__name__)

@user_bp.route("/user/<int:id>")
def user_profile(id):
    user=Profile.query.filter_by(id=id).first()
    if not session.get("user_id")==user.id:
        return redirect("/")
    return render_template("user_profile.html",user=user)