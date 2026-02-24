from dotenv import load_dotenv
from flask import Flask

load_dotenv()


print("Project Started  ")


def create_app():
    app = Flask(__name__)

    return app
