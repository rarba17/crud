from fastapi import APIRouter, HTTPException
from storeapi.models.post import userpost, userpostIn, Comment, CommentIn, userPostWithComment


router = APIRouter()
post_table = {}
comment_table = {}

def find_post(post_id:int):
    return post_table.get(post_id)


@router.post("/post", response_model=userpost)
async def create_post(post: userpostIn):
    data = post.model_dump()
    last_record_id = len(post_table) + 1  # start IDs at 1 for clarity
    new_post = {**data, "id": last_record_id}  # use variable, not string
    post_table[last_record_id] = new_post
    return new_post

@router.get("/post", response_model=list[userpost])
async def get_all_post():
    return list(post_table.values())

@router.post("/Comment", response_model=Comment, status_code=201)
async def create_Comment(comment_in: CommentIn):
    existing_post = find_post(comment_in.post_id)
    if not existing_post:
        raise HTTPException(status_code=404, detail="post not found")
    data = comment_in.model_dump()
    last_record_id = len(comment_table) 
    new_comment = {**data, "id": last_record_id}  # correct id assignment
    comment_table[last_record_id] = new_comment
    return new_comment

@router.get("/post/{post_id}/Comments", response_model=list[Comment])
async def get_comments_on_post(post_id: int):  
    return [comment for comment in comment_table.values() if comment["post_id"] == post_id] #-> list comprehension


@router.get("/post/{post_id}", response_model=userPostWithComment)
async def get_post_with_comments(post_id:int):
    post = find_post(post_id)
    if not post:
        raise HTTPException(status_code=404, detail="post not found")
    
    return {"post": post, "Comments":await get_comments_on_post(post_id),}
    
