Ecommerce.apps import marshmallow


class CategorySchema(marshmallow.Schema):
    id = marshmallow.Integer(dumb_only=True)
    name=marshmallow.String(required=True)
    slug=marshmallow.String(required=True)