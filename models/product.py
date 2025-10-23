from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, func
from sqlalchemy.orm import relationship
from database import Base

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index = True)
    name = Column(String, index = True, nullable = False)
    barcode = Column(String, unique = True, index = True)
    category = Column(String, index = True)
    unit = Column (String, default = "pcs")
    price_1 = Column (Float, default=0)
    price_2 = Column (Float, default=0)
    price_3 = Column (Float, default=0)
    cost_price = Column (Float, default=0)
    stock = Column (Integer, default = 0)
    created_at = Column(DateTime(timezone=True),server_default=func.now())
    updated_at = Column(DateTime(timezone=True),onupdate=func.now())