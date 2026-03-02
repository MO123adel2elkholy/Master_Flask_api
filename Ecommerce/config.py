# # Development Configuration File
# import os

# from sqlalchemy import create_engine as c
# from sqlalchemy.engine.url import URL

# BaseDir = os.path.abspath(os.path.dirname(__file__))
# g = c


# class Config:
#     SECRET_KEY = os.getenv("SECRET_KEY")
#     FLASK_ENV = os.getenv("FLASK_ENV")
#     DEBUG = os.getenv("DEBUG")


# class DevelopmentConfig(Config):
#     url_object = URL.create("sqlite:///ecommerce.db")
#     SQLALCHEMY_DATABASE_URI = url_object
#     # SQLALCHEMY_BINDS = 1
#     pass


# class ProductionConfig(Config):
#     SECRET_KEY = "Product Key "
#     FLASK_ENV = "Poduction"
#     DEBUG = False
#     DEBUG = False


# ...existing code...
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


class ProductionConfig(Config):
    SECRET_KEY = "Product Key "
    FLASK_ENV = "Production"
    DEBUG = False


# ...existing code...
