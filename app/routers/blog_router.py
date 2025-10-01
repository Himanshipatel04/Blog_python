from fastapi import APIRouter, HTTPException
from typing import List
from bson import ObjectId
from app.schemas.blog_schema import BlogCreate, BlogUpdate
from app.models.blog_model import BlogModel
from app.database import db

blog_router = APIRouter(prefix="/blogs", tags=["blogs"])

# Create a blog
@blog_router.post("/", response_model=BlogModel)
def create_blog(blog: BlogCreate):
    blog_dict = blog.dict()
    result = db.blogs.insert_one(blog_dict)
    return {**blog_dict, "_id": str(result.inserted_id)}

# Get all blogs
@blog_router.get("/", response_model=List[BlogModel])
def get_blogs():
    blogs = list(db.blogs.find())
    for b in blogs:
        b["_id"] = str(b["_id"])
    return blogs

# Get single blog by ID
@blog_router.get("/{blog_id}", response_model=BlogModel)
def get_blog(blog_id: str):
    try:
        object_id = ObjectId(blog_id)
    except:
        raise HTTPException(status_code=400, detail="Invalid blog ID format")
    
    blog = db.blogs.find_one({"_id": object_id})
    if not blog:
        raise HTTPException(status_code=404, detail="Blog not found")
    
    blog["_id"] = str(blog["_id"])
    return blog

# Update a blog
@blog_router.put("/{blog_id}", response_model=BlogModel)
def update_blog(blog_id: str, blog: BlogUpdate):
    try:
        object_id = ObjectId(blog_id)
    except:
        raise HTTPException(status_code=400, detail="Invalid blog ID format")
    
    existing_blog = db.blogs.find_one({"_id": object_id})
    if not existing_blog:
        raise HTTPException(status_code=404, detail="Blog not found")
    
    update_data = {k: v for k, v in blog.dict().items() if v is not None}
    db.blogs.update_one({"_id": object_id}, {"$set": update_data})
    
    updated_blog = db.blogs.find_one({"_id": object_id})
    updated_blog["_id"] = str(updated_blog["_id"])
    return updated_blog

# Delete a blog
@blog_router.delete("/{blog_id}")
def delete_blog(blog_id: str):
    try:
        object_id = ObjectId(blog_id)
    except:
        raise HTTPException(status_code=400, detail="Invalid blog ID format")
    
    blog = db.blogs.find_one({"_id": object_id})
    if not blog:
        raise HTTPException(status_code=404, detail="Blog not found")
    
    db.blogs.delete_one({"_id": object_id})
    return {"detail": "Blog deleted successfully"}
