
import os

BaseDir = os.path.abspath(os.path.dirname(__file__))


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY")
    FLASK_ENV = os.getenv("FLASK_ENV")
    DEBUG = os.getenv("DEBUG")


class DevelopmentConfig(Config):
    # valid SQLAlchemy URI string pointing to a file inside the project
    SQLALCHEMY_DATABASE_URI = f"sqlite:///{os.path.join(BaseDir, 'ecommerce.db')}"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    APIFAIRY_TITLE="Ecommerce Project "
    APIFAIRY_UI ="swagger_ui"
    APIFAIRY_VERSION="0.0.1"


class ProductionConfig(Config):
    SECRET_KEY = "Product Key "
    FLASK_ENV = "Production"
    DEBUG = False


# ...existing code...


