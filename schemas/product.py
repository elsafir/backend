from pydantic import BaseModel 
from typing import Optional 
from datetime import datetime 

class ProductBase(BaseModel):
    name : str
    barcode : Optional[str] = None
    category_id : Optional[int] = None
    unit : Optional [str]="pcs"
    price_1 : Optional[float]=0
    price_2 : Optional[float]=0
    price_3 : Optional[float]=0
    cost_price : Optional[float]=0
    stock : Optional[int]=0

class ProductCreate(ProductBase):
    pass
class Product(ProductBase):
    id:int
    created_at:datetime
    updated_at:Optional[datetime]

    class Config:
        orm_mode = True