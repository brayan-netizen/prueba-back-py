from sqlalchemy.orm import Session
from . import models, schemas
from .auth import hash_password, verify_password

# Users
def get_user_by_username(db: Session, username: str):
    return db.query(models.User).filter(models.User.username == username).first()

def authenticate_user(db: Session, username: str, password: str):
    user = get_user_by_username(db, username)
    if not user:
        return False
    if not verify_password(password, user.hashed_password):
        return False
    return user

def create_admin_if_not_exists(db: Session):
    user = get_user_by_username(db, "admin")
    if not user:
        hashed = hash_password("admin123")
        new_user = models.User(username="admin", hashed_password=hashed)
        db.add(new_user)
        db.commit()
        db.refresh(new_user)

# Products
def get_product(db: Session, product_id: int):
    return db.query(models.Product).filter(models.Product.id == product_id).first()

def list_products(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Product).offset(skip).limit(limit).all()

def create_product(db: Session, product: schemas.ProductCreate):
    db_prod = models.Product(
        name=product.name,
        description=product.description,
        price=product.price,
        stock=product.stock,
    )
    db.add(db_prod)
    db.commit()
    db.refresh(db_prod)
    return db_prod

def update_product(db: Session, product_id: int, product: schemas.ProductUpdate):
    db_prod = get_product(db, product_id)
    if not db_prod:
        return None
    db_prod.name = product.name
    db_prod.description = product.description
    db_prod.price = product.price
    db_prod.stock = product.stock
    db.commit()
    db.refresh(db_prod)
    return db_prod

def delete_product(db: Session, product: models.Product):
    db.delete(product)
    db.commit()
