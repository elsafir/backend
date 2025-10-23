from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal
from models.product import Product
from schemas.product import ProductCreate, Product

router = APIRouter(prefix="/products", tags=["products"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
@router.post("/",response_model=Product)
def create_product(product: ProductCreate, db: Session = Depends( get_db)):
    db_product = Product(**product.dict())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

@router.get("/", response_model = list[Product])
def get_all_products(db: Session = Depends(get_db)):
    return db.query(Product).all()
@router.get("/{product_id}", response_model=Product)
def get_product(product_id: int, db: Session = Depends(get_db)):
    product =db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product
@router.put("/{product_id}", response_model=Product)
def update_product(product_id:int, updated: ProductCreate, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product :
        raise HTTPException(status_code=404, detail="Product not found")
    for key, value in updated.dict().items():
        setattr(product,key, value) 
    db.commit()
    db.refresh(product)
    return product
@router.delete("/{product_id}")
def delete_product(product_id:int, db: Session = Depends(get_db)):
    product =db.query(Product).filter(Product.id == product_id).first()
    if not product :
        raise HTTPException(status_code=404, detail="product not found")
    db.delete(product)
    db.commit()
    return {"message" :"Product deleted successfully"}
