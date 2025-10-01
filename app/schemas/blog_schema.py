from pydantic import BaseModel

class BlogCreate(BaseModel):
    title:str
    content:str
    author_name:str

class BlogUpdate(BaseModel):
    title: str|None = None
    content: str|None = None
    author_name:str|None = None