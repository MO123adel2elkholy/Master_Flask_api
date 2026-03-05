# import os

# import sqlalchemy as DataBase
# from dotenv import load_dotenv
# from flask import Flask
# from flask_migrate import Migrate
# from flask_sqlalchemy import SQLAlchemy

# load_dotenv()
# database = SQLAlchemy()
# database_migratins = Migrate()
# print("Project Started  ")


# def create_app(config_type=os.getenv("Config_Type")):
#     app = Flask(__name__)
#     app.config.from_object(config_type)
#     initialize_extensions(app)
#     return app


#  this for creating Databse instace for flask app


# def initialize_extensions(app):
#     database.init_app(app=app)
#     database_migratins.init_app(app=app, database=database)
#     from Ecommerce.apps.models import inventory_models  # noqa: F401




from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
import os 

database = SQLAlchemy()
database_migrations = Migrate()

def create_app(config_type=os.getenv("Config_Type")):
    app = Flask(__name__)

    app.config.from_object(config_type)

    database.init_app(app)
    database_migrations.init_app(app, database)

    from Ecommerce.apps.models import inventory_models # noqa: F401

    return app