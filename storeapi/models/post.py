from pydantic import BaseModel
class userpostIn(BaseModel):
    body: str


class userpost(userpostIn):
    id: int

class CommentIn(BaseModel):
    post_id:int
    body:str

class Comment(CommentIn):
    id:int

class userPostWithComment(BaseModel):
    post:userpost
    Comments:list[Comment]

