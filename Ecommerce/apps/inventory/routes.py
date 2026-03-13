from apifairy import response

from Ecommerce.apps.models.inventory_models import Category
from Ecommerce.apps.schema.new_schema import CategorySchema

from . import inventory_category_api_blueprint, inventory_product_api_blueprint

category_schema = CategorySchema(many=True)


# get categories
@inventory_category_api_blueprint.route("/category", methods=["GET"])
@response(category_schema)
def category():
    return Category.query.all()


#  get prodcuts
@inventory_product_api_blueprint.route("/product", methods=["GET"])
def product():
    return {"Message ": "Product 1 "}
    # return Product.query.all()


from apifairy import body, response

from Ecommerce.apps.models.inventory_models import (
    Product,
)  # Assuming Product model exists
from Ecommerce.apps.schema.new_schema import (  # Assuming ProductSchema exists
    CategorySchema,
    ProductSchema,
)

from . import inventory_category_api_blueprint, inventory_product_api_blueprint

category_schema = CategorySchema()
categories_schema = CategorySchema(many=True)
product_schema = ProductSchema()
products_schema = ProductSchema(many=True)

# ...existing code...


# get categories
# @inventory_category_api_blueprint.route("/category", methods=["GET"])
# @response(categories_schema)
# def category():
#     return Category.query.all()


# create category
@inventory_category_api_blueprint.route("/category", methods=["POST"])
@body(category_schema)
@response(category_schema)
def create_category():
    return Category.create(**request.get_json())


# get category by id
@inventory_category_api_blueprint.route("/category/<int:id>", methods=["GET"])
@response(category_schema)
def get_category(id):
    category = Category.query.get_or_404(id)
    return category


# update category
@inventory_category_api_blueprint.route("/category/<int:id>", methods=["PUT"])
@body(category_schema)
@response(category_schema)
def update_category(id):
    category = Category.query.get_or_404(id)
    category.update(**request.get_json())
    return category


# delete category
@inventory_category_api_blueprint.route("/category/<int:id>", methods=["DELETE"])
def delete_category(id):
    category = Category.query.get_or_404(id)
    category.delete()
    return {"message": "Category deleted"}


# ...existing code...


# get products
# @inventory_product_api_blueprint.route("/product", methods=["GET"])
# @response(products_schema)
# def product():
#     return Product.query.all()


# create product
@inventory_product_api_blueprint.route("/product", methods=["POST"])
@body(product_schema)
@response(product_schema)
def create_product():
    return Product.create(**request.get_json())


# get product by id
@inventory_product_api_blueprint.route("/product/<int:id>", methods=["GET"])
@response(product_schema)
def get_product(id):
    product = Product.query.get_or_404(id)
    return product


# update product
@inventory_product_api_blueprint.route("/product/<int:id>", methods=["PUT"])
@body(product_schema)
@response(product_schema)
def update_product(id):
    product = Product.query.get_or_404(id)
    product.update(**request.get_json())
    return product


# delete product
# @inventory_product_api_blueprint.route("/product/<int:id>", methods=["DELETE"])
# def delete_product(id):
#     product = Product.query.get_or_404(id)
#     product.delete()
#     return {"message": "Product deleted"}


@inventory_product_api_blueprint.route("/product/<int:id>", methods=["DELETE"])
def delete_product(id):
    product = Product.query.get_or_404(id)
    product.delete()
    return {"message": "Product deleted"}
