from fastapi import FastAPI, HTTPException,Depends
from sqlalchemy.orm import Session

import models
import schemas

from database import engine, Base, SessionLocal

Base.metadata.create_all(bind=engine)

app = FastAPI()


# DATABASE SESSION
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def home():
    return {"message": "Welcome to Smart Cafe API"}


@app.post("/menu")
def create_menu_item(menu: schemas.MenuCreate , db: Session = Depends(get_db)):

    new_item = models.Menu(
        name=menu.name,
        price=menu.price
    )

    db.add(new_item)
    db.commit()
    db.refresh(new_item)

    return {
        "message": "Menu item created successfully",
        "data": new_item
    }

@app.get("/menu")
def get_menu(db: Session = Depends(get_db)):

    menu_items = db.query(models.Menu).all()

    return menu_items

@app.get("/menu/{item_id}")
def get_menu_item(item_id:int, db: Session = Depends(get_db)):

    item = db.query(models.Menu).filter(models.Menu.id == item_id).first()

    if item is None:
        raise HTTPException(status_code=404,detail="Item Not Found")

    return item

@app.delete("/menu/{item_id}")
def delete_menu_item(item_id:int, db: Session = Depends(get_db)):

    item = db.query(models.Menu).filter(models.Menu.id == item_id).first()

    if item is None:
        raise HTTPException(status_code=404,detail="Item Not Found")

    db.delete(item)
    db.commit()

    return{
        "message":"Item Deleted Successfully"
    }

@app.put("/menu/{item_id}")
def update_menu_item(item_id:int, updated_item: schemas.MenuUpdate, db: Session = Depends(get_db)):

    item = db.query(models.Menu).filter(models.Menu.id == item_id).first()

    if item is None:
        raise HTTPException(status_code=404,detail="Item Not Found")

    item.name = updated_item.name
    item.price = updated_item.price

    db.commit()
    db.refresh(item)

    return{
        "message":"Item Updated Successfully",
        "data":item
    }