from fastapi import FastAPI
from app.routers.blog_router import blog_router
from app.config import PROD_URL
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Blogging Website API")

origins = [
    "http://localhost:5173", 
    PROD_URL
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],            
    allow_headers=["*"],  
)


app.include_router(blog_router)
