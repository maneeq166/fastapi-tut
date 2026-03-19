from pydantic import BaseModel

class PostCreate(BaseModel):
    title:str
    post:str
