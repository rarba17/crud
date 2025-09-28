from pydantic import BaseModel
class userpostIn(BaseModel):
    body: str


class userpost(userpostIn):
    body: str