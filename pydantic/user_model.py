
from pydantic import BaseModel

class User(BaseModel):
    id:int
    name:str
    is_active:bool

usrDict1 = {
    "id" : "101",
    #"id" : "101a",
    "name" : "Chirag",
    "is_active" : True
}
usrObj = User(**usrDict1)
print(usrObj)
