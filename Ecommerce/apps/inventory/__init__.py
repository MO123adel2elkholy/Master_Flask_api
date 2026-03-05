# Run pip install flask-blueprint
from flask import Blueprint

inventory_category_api_blueprint = Blueprint(
    "inventory_category_api_blueprint", __name__
)
inventory_product_api_blueprint = Blueprint("inventory_product_api_blueprint", __name__)

from . import routes  # noqa: F401
