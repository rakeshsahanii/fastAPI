from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional
from fastapi.params import Body




app = FastAPI()


class Post_items(BaseModel):
    title: str
    content: str
    published: bool = True
    rating: Optional[int] = None

Posts = [{"title": "title of post 1", "content": "content of post 1", "id": 1},
        {"title": "favorite food", "content": "I like pizza", "id": 2}]



@app.get("/")
def get_item():
    return {"message": Posts}

@app.get("/items")
def get_items():
    return {"take your items"}

@app.post("/items")
def update_items(Posts:Post_items):

    print(Posts)
    return {"data": Posts}


