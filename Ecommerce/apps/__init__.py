import os

import sqlalchemy as DataBase
from dotenv import load_dotenv
from flask import Flask
from flask_sqlalchemy import SQLAlchemy

load_dotenv()
database = SQLAlchemy()
print("Project Started  ")


def create_app(config_type=os.getenv("Gonfig_Type")):
    app = Flask(__name__)
    app.config.from_object(config_type)
    initialize_extensions(app)
    return app


#  this for creating Databse instace for flask app


def initialize_extensions(app):
    database.init_app(app=app)
