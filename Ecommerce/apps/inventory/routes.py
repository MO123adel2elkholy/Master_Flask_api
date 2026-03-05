from . import inventory_category_api_blueprint
from Ecommerce.apps.schema.new_schema import CategorySchema
@inventory_category_api_blueprint.route('/category' , methods=['GET'])
def category():
    pass

