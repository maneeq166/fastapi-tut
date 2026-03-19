from fastapi import FastAPI, HTTPException
from app.schema import PostCreate

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Hello world"}

@app.get("/hello")
def hello():
    return {"message": "Hello!"}

@app.get("/hello/{name}")
def hello_name(name: str):
    if(name.isdigit()):
        raise HTTPException(status_code=400, detail="Name should not be a number")
    return {"message": f"Hello, {name}!"}

@app.post("/posts")
def post_create(post:PostCreate):
    new_post = {"title":post.title,"post":post.post}
    return {"message":new_post}
