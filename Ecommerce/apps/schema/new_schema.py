# Ecommerce.apps import marshmallow
from flask_marshmallow import Marshmallow

marshmallow = Marshmallow()


class CategorySchema(marshmallow.Schema):
    id = marshmallow.Integer(dump_only=True)
    name = marshmallow.String(required=True)
    slug = marshmallow.String(required=True)
