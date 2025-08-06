from contextlib import asynccontextmanager
from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from datetime import timedelta

from . import models, schemas, crud, auth
from .database import engine
from .auth import create_access_token
from .deps import get_current_active_user

models.Base.metadata.create_all(bind=engine)

@asynccontextmanager
async def lifespan(_: FastAPI):
    db = next(auth.get_db())
    crud.create_admin_if_not_exists(db)
    yield

app = FastAPI(title="E-commerce Catalog Challenge", lifespan=lifespan)

@app.post("/login", response_model=schemas.Token)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(auth.get_db)):
    user = crud.authenticate_user(db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(status_code=401, detail="Incorrect username or password")
    access_token_expires = timedelta(minutes=auth.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.username}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}

@app.get("/products", response_model=list[schemas.ProductOut])
def list_all_products(skip: int = 0, limit: int = 100,
                      db: Session = Depends(auth.get_db),
                      _: models.User = Depends(get_current_active_user)):
    return crud.list_products(db, skip=skip, limit=limit)

@app.get("/products/{product_id}", response_model=schemas.ProductOut)
def get_product(product_id: int,
                db: Session = Depends(auth.get_db),
                _: models.User = Depends(get_current_active_user)):
    prod = crud.get_product(db, product_id)
    if not prod:
        raise HTTPException(status_code=404, detail="Product not found")
    return prod

@app.post("/products", response_model=schemas.ProductOut, status_code=201)
def create_product(product: schemas.ProductCreate,
                   db: Session = Depends(auth.get_db),
                   _: models.User = Depends(get_current_active_user)):
    return crud.create_product(db, product)

@app.put("/products/{product_id}", response_model=schemas.ProductOut)
def update_product(product_id: int,
                   product: schemas.ProductUpdate,
                   db: Session = Depends(auth.get_db),
                   _: models.User = Depends(get_current_active_user)):
    updated = crud.update_product(db, product_id, product)
    if not updated:
        raise HTTPException(status_code=404, detail="Product not found")
    return updated

@app.delete("/products/{product_id}", status_code=204)
def delete_product(product_id: int,
                   db: Session = Depends(auth.get_db),
                   _: models.User = Depends(get_current_active_user)):
    prod = crud.get_product(db, product_id)
    if not prod:
        raise HTTPException(status_code=404, detail="Product not found")
    crud.delete_product(db, prod)