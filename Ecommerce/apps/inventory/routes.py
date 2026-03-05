from . import inventory_category_api_blueprint
from Ecommerce.apps.schema.new_schema import CategorySchema
from apifairy import response 
category_schema = CategorySchema(many=True)
@inventory_category_api_blueprint.route('/category' , methods=['GET'])
@response(category_schema)
def category():
    pass

