from pydantic import BaseModel

class MenuCreate(BaseModel):
    name: str
    price: int

class MenuUpdate(BaseModel):
    name: str
    price: int