import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from dotenv import load_dotenv

load_dotenv()

db = SQLAlchemy()
DB_NAME = "database.db"

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-default-key')
    
    # Use DATABASE_URL if set, otherwise fall back to local SQLite
    database_url = os.getenv('DATABASE_URL')
    if not database_url:
         database_url = f"sqlite:///{DB_NAME}"
    
    # Fix for Heroku/Postgres URL starting with postgres:// instead of postgresql://
    if database_url.startswith("postgres://"):
        database_url = database_url.replace("postgres://", "postgresql://", 1)
        
    app.config['SQLALCHEMY_DATABASE_URI'] = database_url
    db.init_app(app)





    from .views import views
    from .auth import auth
    app.register_blueprint(views, url_prefix='/')
    app.register_blueprint(auth, url_prefix='/')

    from .models import User, Note
    create_database(app)

    login_manager = LoginManager()
    login_manager.login_view = 'auth.login'
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(id):
        return User.query.get(int(id))

    return app

def create_database(app):
    with app.app_context():
        db.create_all()
        print(f"✅ Database ready at: {DB_NAME}")






# import os
# from flask import Flask
# from flask_sqlalchemy import SQLAlchemy
#
# db = SQLAlchemy()
#
# DB_NAME = "database.db"
#
# def create_app():
#     app = Flask(__name__)
#     app.config['SECRET_KEY'] = 'iloverhysand'
#
#     # Absolute path for the DB
#     db_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), DB_NAME)
#     app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{db_path}"
#
#     db.init_app(app)
#
#     from .views import views
#     from .auth import auth
#     app.register_blueprint(views, url_prefix='/')
#     app.register_blueprint(auth, url_prefix='/')
#
#     from .models import User, Note  # ✅ must import models before creating DB
#
#     create_database(app,db_path)
#
#     return app
#
#
# def create_database(app, db_path):
#     if not os.path.exists(db_path):
#         with app.app_context():
#             db.create_all()
#             print(f"✅ Created database at: {db_path}")
#     else:
#         print(f"✔️ Database already exists")
#








# from flask import

# from flask_sqlalchemy import SQLAlchemy
# import os
# from os import path
#
# db=SQLAlchemy()
# DB_NAME="database.db"
#
# def create_app():
#     app=Flask(__name__)
#     app.config['SECRET_KEY']='iloverhysand'
#     app.config['SQLALCHEMY_DATABASE_URI']=f'sqlite:///{DB_NAME}'
#     db.init_app(app)
#
#     from .views import views
#     from .auth import auth
#
#     app.register_blueprint(views,url_prefix='/')
#     app.register_blueprint(auth,url_prefix='/')
#
#     from .models import User,Note
#     create_database(app)
#
#
#
#     return app
# # def create_database(app):
# #     if not path.exists('website'+ DB_NAME):
# #         with app.app_context():
# #
# #             db.create_all()
# #             print('Created database!')
# #             print("Created database at:", os.path.abspath(full_path))
# #
# import os
#
# # def create_database(app):
# #     from .models import User, Note
# #     full_path = os.path.join('website', DB_NAME)
# #     if not path.exists(full_path):
# #         with app.app_context():
# #             db.create_all()
# #             print("Created database at:", os.path.abspath(full_path))
# def create_database(app):
#     from .models import User, Note  # ✅ Ensure models are loaded
#
#     db_path = os.path.join("website", DB_NAME)
#     full_path = os.path.abspath(db_path)
#
#     if not os.path.exists(db_path):
#         with app.app_context():
#             db.create_all()
#             print("✅ Created database at:", full_path)
#     else:
#         print("✔️ Database already exists at:", full_path)
# import os
# import os
# print(os.path.isfile("website/database.db"))  # Should print True
#
# db_path = os.path.join("website", "database.db")
#
# if os.path.exists(db_path):
#     print("✅ Confirmed: database.db EXISTS")
# else:
#     print("❌ File does NOT exist (despite earlier message)")
