# Development Configuration File

import os

BaseDir = os.path.abspath(os.path.dirname(__file__))


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY")
    FLASK_ENV = os.getenv("FLASK_ENV")
    DEBUG = os.getenv("DEBUG")


class DevelopmentConfig(Config):
    pass


class ProductionConfig(Config):
    SECRET_KEY = "Product Key "
    FLASK_ENV = "Poduction"
    DEBUG = False
