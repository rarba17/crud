from fastapi import FastAPI
from storeapi.post import userpost, userpostIn

app = FastAPI()




post_table = {}


@app.post("/post", response_model=userpost)
async def create_post(post: userpostIn):
    data = post.model_dump()
    last_record_id = len(post_table)
    new_post = {**data, "id": "last_record_id"}
    post_table[last_record_id] = new_post
    return new_post


@app.get("/post", response_model=list[userpost])
async def get_all_post():
    return list(post_table.values())
