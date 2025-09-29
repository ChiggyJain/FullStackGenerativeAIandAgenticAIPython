

from pydantic import BaseModel

class Product(BaseModel):
    id:int
    name:str
    is_active:bool = True

p1 = Product(id=11, name="Shoes", is_active=False)
p2 = Product(id=11, name="Shoes")
p3 = Product(name="Shoes", is_active=True)