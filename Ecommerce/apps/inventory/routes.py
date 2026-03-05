from apifairy import response

from Ecommerce.apps.models.inventory_models import Category
from Ecommerce.apps.schema.new_schema import CategorySchema

from . import inventory_category_api_blueprint, inventory_product_api_blueprint

category_schema = CategorySchema(many=True)


@inventory_category_api_blueprint.route("/category", methods=["GET"])
@response(category_schema)
def category():
    return Category.query.all()


@inventory_product_api_blueprint.route("/product", methods=["GET"])
def product():
    return {"Message ": "Product 1 "}
    # return Product.query.all()
