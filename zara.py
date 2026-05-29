from fastapi import FastAPI
from pydantic import BaseModel
from typing import Any, Optional

app = FastAPI()


class ChatRequest(BaseModel):
    user_id: str
    thread_id: str
    message: str

class ResponseModel(BaseModel):
    code: int = 0
    msg: str = "success"
    data: Optional[Any] = None
@app.post("/chat", response_model=ResponseModel)
def chat(request: ChatRequest):
    user_id = request.user_id
    thread_id = request.thread_id
    message = request.message
    print(f"Received chat request from user {user_id} in thread {thread_id}: {message}")
    return {
        "code": 0,
        "msg": "success",
        "data": {
            "user_id": request.user_id,
            "thread_id": request.thread_id,
            "message": request.message
        }
    }

# uvicorn main:app --reload --port 8001

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("zara:app", host="0.0.0.0", port=8080, reload=True)# , workers=4
# 帮我比较一下英伟达和 AMD 哪个更值得关注
# 帮我分析一下特斯拉股票
"""
curl -X POST "http://127.0.0.1:8080/chat" \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": "u123",
    "thread_id": "t456",
    "message": "你好"
  }'
"""