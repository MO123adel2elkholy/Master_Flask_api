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


import os

from apifairy import APIFairy
from flask import Flask
from flask_marshmallow import Marshmallow
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy

database = SQLAlchemy()
database_migrations = Migrate()
marshmallow = Marshmallow()
apifairyobj = APIFairy()


def create_app(config_type=os.getenv("Config_Type")):
    app = Flask(__name__)

    app.config.from_object(config_type)

    database.init_app(app)
    database_migrations.init_app(app, database)

    from Ecommerce.apps.models import inventory_models  # noqa: F401

    marshmallow.init_app(app)
    register_blueprint(app)
    apifairyobj.init_app(app)

    return app


def register_blueprint(app):

    from Ecommerce.apps.inventory import (  # noqa: F401                       # noqa: F401
        inventory_category_api_blueprint,
        inventory_product_api_blueprint,
    )

    app.register_blueprint(inventory_category_api_blueprint, url_prefix="/api")
    app.register_blueprint(inventory_product_api_blueprint, url_prefix="/api")
