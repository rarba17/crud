from pydantic import BaseModel
class userpostIn(BaseModel):
    body: str


class userpost(userpostIn):
    id: int

class CommentIn(BaseModel):
    body:str
    post_id:int
    

class Comment(CommentIn):
    id:int

class userPostWithComment(BaseModel):
    post:userpost
    Comments:list[Comment]

