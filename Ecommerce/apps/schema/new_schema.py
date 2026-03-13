# Ecommerce.apps import marshmallow
from flask_marshmallow import Marshmallow

marshmallow = Marshmallow()


# class CategorySchema(marshmallow.Schema):
#     id = marshmallow.Integer(dump_only=True)
#     name = marshmallow.String(required=True)
#     slug = marshmallow.String(required=True)


from Ecommerce.apps import create_app  # Assuming create_app is accessible

app = create_app()
ma = Marshmallow(app)

# Then change class CategorySchema(ma.SQLAlchemyAutoSchema): etc.


from marshmallow import fields

from Ecommerce.apps.models.inventory_models import (
    Attribute,
    AttributeValue,
    Category,
    Product,
    Product_ProductType,
    ProductImage,
    ProductLine,
    ProductLine_Attribute,
    ProductType,
    SeasonEvent,
)


# Base schemas using ma.SQLAlchemyAutoSchema for automatic field generation
class CategorySchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Category
        load_instance = True
        include_fk = True

    # Handle self-referential parent
    parent = fields.Nested(lambda: CategorySchema(exclude=("parent",)), allow_none=True)


class ProductSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Product
        load_instance = True
        include_fk = True

    # Nested relationships
    category = fields.Nested(CategorySchema, exclude=("products",))
    seasonevent = fields.Nested("SeasonEventSchema", allow_none=True)


class ProductLineSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = ProductLine
        load_instance = True
        include_fk = True

    # Nested product
    product = fields.Nested(ProductSchema, exclude=("productlines",))


class ProductImageSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = ProductImage
        load_instance = True
        include_fk = True

    # Nested productline
    productline = fields.Nested(ProductLineSchema, exclude=("images",))


class SeasonEventSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = SeasonEvent
        load_instance = True


class AttributeSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Attribute
        load_instance = True


class AttributeValueSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = AttributeValue
        load_instance = True
        include_fk = True

    # Nested attribute
    attribute = fields.Nested(AttributeSchema, exclude=("values",))


class ProductTypeSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = ProductType
        load_instance = True
        include_fk = True

    # Handle self-referential parent
    parent = fields.Nested(
        lambda: ProductTypeSchema(exclude=("parent",)), allow_none=True
    )


# Many-to-many junction schemas
class Product_ProductTypeSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Product_ProductType
        load_instance = True
        include_fk = True

    product = fields.Nested(ProductSchema, exclude=("producttypes",))
    producttype = fields.Nested(ProductTypeSchema, exclude=("products",))


class ProductLine_AttributeSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = ProductLine_Attribute
        load_instance = True
        include_fk = True

    attribute = fields.Nested(AttributeSchema, exclude=("productlines",))
    productline = fields.Nested(ProductLineSchema, exclude=("attributes",))


# Additional schemas for collections (many=True versions)
categories_schema = CategorySchema(many=True)
products_schema = ProductSchema(many=True)
productlines_schema = ProductLineSchema(many=True)
productimages_schema = ProductImageSchema(many=True)
seasonevents_schema = SeasonEventSchema(many=True)
attributes_schema = AttributeSchema(many=True)
attributevalues_schema = AttributeValueSchema(many=True)
producttypes_schema = ProductTypeSchema(many=True)
product_producttypes_schema = Product_ProductTypeSchema(many=True)
productline_attributes_schema = ProductLine_AttributeSchema(many=True)
product_producttypes_schema = Product_ProductTypeSchema(many=True)
productline_attributes_schema = ProductLine_AttributeSchema(many=True)
producttypes_schema = ProductTypeSchema(many=True)
product_producttypes_schema = Product_ProductTypeSchema(many=True)
productline_attributes_schema = ProductLine_AttributeSchema(many=True)
product_producttypes_schema = Product_ProductTypeSchema(many=True)
productline_attributes_schema = ProductLine_AttributeSchema(many=True)
