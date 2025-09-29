
from pydantic import BaseModel, Field, field_validator, model_validator, computed_field, ConfigDict
from typing import List, Dict, Optional, Union
from soupsieve.util import lower
from datetime import datetime

class DateTime(BaseModel):
    createdAt:datetime
    model_config = ConfigDict(
        json_encoders={datetime: lambda v:v.strftime('%d-%m-%Y')}
    )
dateTimeData = DateTime(
    createdAt = datetime(2025,9, 22, 14, 30)
)
print(f"DateTime-Model-Data:{dateTimeData}")
print(f"DateTime-Model-Dump-Data:{dateTimeData.model_dump()}")
print(f"DateTime-Model-Json-Data:{dateTimeData.model_dump_json()}")


class Cart(BaseModel):
    user_id: int
    items: List[str]
    quantities: Dict[str, int]

cartDataDict = {
    "user_id" : 111,
    "items" : ["laptop", "mouse"],
    "quantities" : {"laptop":1, "mouse":2}
}
cartModelObj = Cart(**cartDataDict)
print(f"CartModel-Data: {cartModelObj}")

class BlogPost(BaseModel):
    title:str
    content:str
    image_url:Optional[str] = None

blogPostDataDict = {
    "title" : "Title-Test1",
    "content" : "Content-Test1",
    "image_url" : None
}
blogPostModelObj = BlogPost(**blogPostDataDict)
print(f"BlogPostModel-Data: {blogPostModelObj}")

## recursive model
class Comment(BaseModel):
    id:int
    content:str
    replies:Optional[List['Comment']] =  None
Comment.model_rebuild()

commentCnt = Comment(
    id=1,
    content="Comment1",
    replies=[
        Comment(id=2, content="Reply1"),
        Comment(id=3, content="Reply2"),
        Comment(id=3, content="Reply3", replies=[
            Comment(id=4, content="Reply4")
        ])
    ]
)
print(f"Comment-Model-Date: {commentCnt}")

class TextContent(BaseModel):
    type:str="Text"
    content:str
class ImageContent(BaseModel):
    type:str="Image"
    url:str
    alt_text:str
class Article(BaseModel):
    title:str
    sections:List[Union[TextContent, ImageContent]]
articleData = {
    "title" : "Article1",
    "sections":[
        {
            "type":"Text",
            "content":"TextContent1"
        },
        {
            "type":"Image",
            "url":"ImageUrl1",
            "alt_text":"ImageAltText1"
        },
{
            "type":"Text",
            "content":"TextContent2"
        },
    ]
}
print(f"Article-Model-Data:{articleData}")

class Address(BaseModel):
    country:str
    state:str
    city:str
    street:str
    pincode:int

class Employee(BaseModel):

    id:int
    first_name:str = Field(
        ...,
        min_length=3,
        max_length=100,
        description="Enter employee first name details",
        examples=["Chirag D Jain"]
    )
    last_name: str = Field(
        ...,
        min_length=3,
        max_length=100,
        description="Enter employee last name details",
        examples=["Chirag D Jain"]
    )
    salary:int = Field(
        ...,
        ge=0,
        le=100000,
        description="Enter employee salary"
    )
    email:str
    address:Address

    @computed_field()
    @property
    def total_annual_salary(self) -> int:
        return self.salary * 12

    @field_validator('first_name')
    def validateFirstName(cls, fieldValue):
        if fieldValue.endswith("ain"):
            raise ValueError("Not allowed ain characters in first-name ending string. Field-Validator")
        return fieldValue

    @field_validator('first_name', 'last_name')
    def validateFirstAndLastName(cls, fieldValue):
        if fieldValue.endswith("ain"):
            raise ValueError("Not allowed ain characters in first-name/last-name ending string. Field-Validator")
        return fieldValue

    @field_validator('email')
    def makeEmailLowerCase(cls, fieldValue):
        return lower(fieldValue)

    @model_validator(mode='after')
    def validateFirstName1(cls, allFieldValuesDict):
        if allFieldValuesDict.first_name.endswith("ain"):
            raise ValueError("Not allowed ain characters in name ending string. Model-Validator")
        return allFieldValuesDict

employeeDataDict = {
    "id" : 101,
    "first_name" : "Chirag",
    "last_name" : "Jaiin",
    'email' : "cJain9975@gmail.com",
    "salary" : 90000,
    "address" : {
        "country":"India",
        "state":"MH",
        "city":"Bhiwandi",
        "street":"Kaneri",
        "pincode":"421302"
    }
}
employeeModelObj = Employee(**employeeDataDict)
print(f"EmployeeModel-Data: {employeeModelObj}")







