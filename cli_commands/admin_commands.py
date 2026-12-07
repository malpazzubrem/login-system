from flask import Blueprint
from models import Profile
from getpass import getpass
from extensions import bcrypt,db

admin_commands = Blueprint("admin_commands",__name__)

@admin_commands.cli.command("create-admin")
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

@admin_commands.cli.command("delete-admin")
def remove_admin():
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

@admin_commands.cli.command("list-admins")
def list_admins():
    data = Profile.query.filter_by(is_admin=True)
    for i in data:
        print(i.username)