print("inventory models Called ")
import uuid

from sqlalchemy import (
    DECIMAL,
    Boolean,
    Column,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    String,
    Text,
)

from Ecommerce.apps import database as db


class Category(db.Model):
    __tablename__ = "category"
    id = Column(Integer, primary_key=True)
    name = Column(String(200), unique=True, nullable=False)
    slug = Column(String(200), unique=True, nullable=False)
    is_active = Column(Boolean, default=False)
    parent = Column(Integer, ForeignKey("category.id"))

    def __repr__(self) -> str:
        return f"<Name: {self.name}>"


class SeasonEvent(db.Model):
    __tablename__ = "seasonevent"
    id = Column(Integer, primary_key=True)
    name = Column(String(200), unique=True, nullable=False)
    started_at = Column(DateTime)
    ended_at = Column(DateTime)

    def __repr__(self) -> str:
        return f"<Name: {self.name}>"


class Product(db.Model):
    __tablename__ = "product"
    id = Column(Integer, primary_key=True)
    pid = Column(
        String(36), unique=True, nullable=False, default=lambda: str(uuid.uuid4())
    )
    name = Column(String(200), unique=True, nullable=False)
    slug = Column(String(200), unique=True, nullable=False)
    description = Column(Text)
    is_active = Column(Boolean, default=False)
    is_digital = Column(Boolean, default=False)
    created_at = Column(DateTime, server_default=db.text("CURRENT_TIMESTAMP"))
    updated_at = Column(
        DateTime, server_default=db.text("CURRENT_TIMESTAMP"), onupdate=db.func.now()
    )
    category = Column(Integer, ForeignKey("category.id"))
    Stock_status = Column(String(200), default="Out_Of_Stock")
    seasonevent_id = parent = Column(
        Integer, ForeignKey("seasonevent.id"), nullable=True
    )

    def __repr__(self) -> str:
        return f"<Name: {self.name}>"


class ProductLine(db.Model):
    __tablename__ = "productline"
    id = Column(Integer, primary_key=True)
    sku = Column(
        String(36), unique=True, nullable=False, default=lambda: str(uuid.uuid4())
    )
    price = Column(
        DECIMAL(5, 2),
    )
    stock_count = Column(Integer, default=0)
    order = Column(Integer, default=0)
    weight = Column(Float, default=0.0)
    is_active = Column(Boolean, default=False)
    created_at = Column(DateTime, server_default=db.text("CURRENT_TIMESTAMP"))
    updated_at = Column(
        DateTime, server_default=db.text("CURRENT_TIMESTAMP"), onupdate=db.func.now()
    )
    product_id = Column(Integer, ForeignKey("product.id"))

    def __repr__(self) -> str:
        return f"<Name: {self.sku}>"


class ProductImage(db.Model):
    __tablename__ = "productimage"
    id = Column(Integer, primary_key=True)
    alt_text = Column(String(200), unique=True, nullable=False)
    url = Column(String(200), unique=True, nullable=False)
    is_active = Column(Boolean, default=False)
    order = Column(Integer)
    productline_id = Column(Integer, ForeignKey("productLine.id"))

    def __repr__(self) -> str:
        return f"<productImage: {self.alt_text}>"
