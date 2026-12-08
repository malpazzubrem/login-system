from flask import Blueprint, render_template,request,session,redirect
from models import Profile,db
from extensions import bcrypt

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/login",methods=["GET","POST"])
def login():
    if request.method=="POST":
        username=request.form["username"]
        password=request.form["password"] #getting userdata
    
        if username != '' and password != '':
            user = Profile.query.filter_by(username=username).first() #getting base data

            if user == None:
                print("wrong username")
                return render_template("log_in.html",error="Wrong username or password")

            user_1 = bcrypt.check_password_hash(user.password, password) #checking passwords

            if user_1 and user.is_admin:
                session["user_id"] = user.id
                session["is_admin"] = user.is_admin
                print("admin login")
                return redirect('/admin')

            elif user_1:
                print('login successful')
                session["user_id"] = user.id
                return redirect(f"/user/{user.id}")
            
            else:
                print('wrong password')
                return render_template("log_in.html",error="Wrong username or password")

    return render_template("log_in.html")

@auth_bp.route("/signin",methods=["GET","POST"])
def signin():
    if request.method=="POST":
        username=request.form["username"]
        password=request.form["password"]

        hashed = bcrypt.generate_password_hash(password).decode('utf-8') #hashing passwords
        try:
            if username != '' and password != '':
                p = Profile(username=username, password=hashed) #saving in sql
                db.session.add(p)
                db.session.commit()
                user = Profile.query.filter_by(username=username).first()
                session["user_id"] = user.id
                return redirect(f"/user/{user.id}")
        except:
            return render_template("sign_in.html",error="User with this username already exists")

    return render_template("sign_in.html")

@auth_bp.route("/logout")
def loging_out():
    print("admin/user loging out")
    session.clear()
    return redirect("/")