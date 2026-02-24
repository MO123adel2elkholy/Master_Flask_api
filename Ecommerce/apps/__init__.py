import os

from dotenv import load_dotenv
from flask import Flask

load_dotenv()


print("Project Started  ")


def create_app(config_type=os.getenv("Gonfig_Type")):
    app = Flask(__name__)
    app.config.from_object(config_type)

    return app
