from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from os import path

db = SQLAlchemy()
DB_NAME = "database.db"

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'STEMI0908'                     # ensure secret key is set
    db_path = path.join(path.dirname(__file__), DB_NAME)       # DB inside package
    app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{db_path}"
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    db.init_app(app)

    # Initialize Flask-Login
    login_manager = LoginManager()
    login_manager.login_view = 'auth.auth_page'
    login_manager.login_message = 'Please log in to access this page.'
    login_manager.login_message_category = 'warning'
    login_manager.init_app(app)

    from .views import views
    from .auth import auth
    from .models import User, MenuItem, Order   # import models before create_all

    app.register_blueprint(views, url_prefix='/')
    app.register_blueprint(auth, url_prefix='/')

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    create_database(app)

    @app.errorhandler(404)
    def page_not_found(error):
        return render_template('pages/404.html')

    return app

def create_database(app):
    db_path = path.join(path.dirname(__file__), DB_NAME)
    if not path.exists(db_path):
        with app.app_context():
            db.create_all()
        print('Database created!')