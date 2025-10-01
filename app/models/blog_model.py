from pydantic import BaseModel, Field
from bson import ObjectId
from datetime import datetime
from typing import Any
from pydantic_core import core_schema

class PyObjectId(ObjectId):
    @classmethod
    def __get_pydantic_core_schema__(cls, source_type: Any, handler: Any) -> core_schema.CoreSchema:
        return core_schema.no_info_plain_validator_function(cls.validate)

    @classmethod
    def validate(cls, v):
        if not ObjectId.is_valid(v):
            raise ValueError("Invalid ObjectId")
        return ObjectId(v)

    @classmethod
    def __get_pydantic_json_schema__(cls, core_schema_: core_schema.CoreSchema, handler: Any):
        return {"type": "string"}


# Full Blog model returned by API
class BlogModel(BaseModel):
    id: PyObjectId = Field(default_factory=PyObjectId, alias="_id")
    title: str
    content: str
    author_name: str
    created_at: datetime = Field(default_factory=datetime.utcnow)

    model_config = {
        "populate_by_name": True,
        "json_encoders": {ObjectId: str, datetime: lambda v: v.isoformat()},
    }


# Schema used for creating a new blog
class BlogCreate(BaseModel):
    title: str
    content: str
    author_name: str


# Schema used for updating a blog
class BlogUpdate(BaseModel):
    title: str | None = None
    content: str | None = None
    author_name: str | None = None
