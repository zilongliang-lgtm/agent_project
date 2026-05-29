from typing import Optional
from uuid import uuid4

from fastapi import FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

# 这里先假设你的 agent.py 里面会提供这个函数
# 后面我们再单独写 agent.py
from agent import chat_with_agent


app = FastAPI(
    title="DeepAgent API",
    description="FastAPI interface for user-facing DeepAgent",
    version="0.1.0",
)


# =========================
# CORS 配置
# =========================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 生产环境建议改成你的前端域名
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# =========================
# 请求模型
# =========================

class ChatRequest(BaseModel):
    message: str = Field(..., description="用户输入的消息")
    thread_id: Optional[str] = Field(
        default=None,
        description="对话 ID；不传表示创建新对话"
    )


# =========================
# 响应模型
# =========================

class ChatResponse(BaseModel):
    user_id: str
    thread_id: str
    answer: str
    new_thread: bool


# =========================
# 健康检查接口
# =========================

@app.get("/health")
def health():
    return {
        "status": "ok"
    }


# =========================
# 聊天接口
# =========================

@app.post("/chat", response_model=ChatResponse)
def chat(
    request: ChatRequest,
    x_user_id: Optional[str] = Header(default=None),
):
    """
    用户聊天接口。

    Header:
        X-User-Id: user_001

    Body:
        {
            "message": "我喜欢中文回答，请记住。",
            "thread_id": "可选，不传则创建新对话"
        }
    """

    # 1. 校验 user_id
    if not x_user_id:
        raise HTTPException(
            status_code=400,
            detail="Missing X-User-Id header."
        )

    user_id = x_user_id.strip()

    if not user_id:
        raise HTTPException(
            status_code=400,
            detail="X-User-Id cannot be empty."
        )

    # 2. 校验 message
    message = request.message.strip()

    if not message:
        raise HTTPException(
            status_code=400,
            detail="message cannot be empty."
        )

    # 3. 处理 thread_id
    if request.thread_id:
        thread_id = request.thread_id.strip()
        new_thread = False
    else:
        thread_id = str(uuid4())
        new_thread = True

    if not thread_id:
        raise HTTPException(
            status_code=400,
            detail="thread_id cannot be empty."
        )

    # 4. 调用 Agent
    try:
        answer = chat_with_agent(
            user_id=user_id,
            thread_id=thread_id,
            message=message,
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Agent error: {str(e)}"
        )

    # 5. 返回结果
    return ChatResponse(
        user_id=user_id,
        thread_id=thread_id,
        answer=answer,
        new_thread=new_thread,
    )


# =========================
# 本地直接运行
# =========================

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
    )