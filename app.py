from flask import Flask
from flask_session import Session
from getpass import getpass
import os
global user
from models import Profile
from extensions import bcrypt,db
from routes.main import main_bp
from routes.auth import auth_bp
from routes.admin_page import admin_bp

app = Flask(__name__)


app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///site.db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False #configuring base

app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem" #configuring session
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", os.urandom(32))

Session(app)
db.init_app(app)

@app.cli.command("create-admin")
def create_admin():
    username = input("write admin username: ")
    if Profile.query.filter_by(username=username).first():
        print("That username already exists.")
        return
    password = getpass("Password: ")
    hashed = bcrypt.generate_password_hash(password).decode('utf-8')
    user = Profile(username=username,password=hashed ,is_admin=True)

    db.session.add(user)
    db.session.commit()
    print("admin user created")

@app.cli.command("delete-admin")
def delete_admin():
    username = input("write admin username: ")
    data = Profile.query.filter_by(username=username).first()
    if data==None:
        print("no admin found")
        return
    
    print("are you sure? [y/n]")
    ans = input()

    if ans == "y":
        db.session.delete(data)
        db.session.commit()
        print("admin removed")

    else:
        print("aborted")

@app.cli.command("list-admins")
def list_admins():
    data = Profile.query.filter_by(is_admin=True)
    for i in data:
        print(i.username)

app.register_blueprint(main_bp)

app.register_blueprint(auth_bp)

app.register_blueprint(admin_bp)

if __name__ == "__main__":
    with app.app_context(): 
        db.create_all() 
    app.run(debug=True)