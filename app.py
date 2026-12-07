from flask import Flask
from flask_session import Session
import os
global user
from extensions import db
from routes.user_page import user_bp
from routes.main import main_bp
from routes.auth import auth_bp
from routes.admin_page import admin_bp
from cli_commands.admin_commands import admin_commands

app = Flask(__name__)


app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///site.db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False #configuring base

app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem" #configuring session
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", os.urandom(32))

Session(app)
db.init_app(app)

app.register_blueprint(admin_commands)

app.register_blueprint(main_bp)

app.register_blueprint(user_bp)

app.register_blueprint(auth_bp)

app.register_blueprint(admin_bp)

if __name__ == "__main__":
    with app.app_context(): 
        db.create_all() 
    app.run(debug=True)