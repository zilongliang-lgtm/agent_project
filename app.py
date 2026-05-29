# from typing import Optional
# from uuid import uuid4

# from fastapi import FastAPI, Header, HTTPException
# from pydantic import BaseModel

# from deepagents import create_deep_agent
# from deepagents.backends import CompositeBackend, StateBackend, StoreBackend

# from langgraph.store.memory import InMemoryStore
# from langgraph.checkpoint.memory import InMemorySaver

# # 学习阶段用内存版
# store = InMemoryStore()
# checkpointer = InMemorySaver()

# # 简单缓存：每个 user_id 一个 agent
# agents = {}




# def get_agent_for_user(user_id: str):
#     """
#     给每个用户创建一个 Agent。
#     这个 Agent 的 /memories/ 会按 user_id 隔离。
#     """

#     if user_id in agents:
#         return agents[user_id]

#     agent = create_deep_agent(
#         model="google_genai:gemini-3.5-flash",
#         instructions="""
# 你是一个有长期记忆能力的助手。

# 如果用户表达了长期偏好，或者明确说“请记住”，
# 你应该把这些信息保存到 /memories/preferences.md。

# 适合保存：
# - 用户语言偏好
# - 回答风格偏好
# - 代码语言偏好
# - 长期项目背景
# - 用户明确要求记住的信息

# 不要保存：
# - 密码
# - API Key
# - 身份证号
# - 银行卡号
# - 临时闲聊
# """,
#         memory=["/memories/preferences.md"],
#         skills=["/skills/"],
#         backend=CompositeBackend(
#             default=StateBackend(),
#             routes={
#                 "/memories/": StoreBackend(
#                     namespace=lambda rt, user_id=user_id: ("users", user_id),
#                 ),
#                 "/skills/": StoreBackend(
#                     namespace=lambda rt, user_id=user_id: ("users", user_id),
#                 ),
#             },
#         ),
#         store=store,
#         checkpointer=checkpointer,
#     )

#     agents[user_id] = agent
#     return agent


# @app.post("/chat", response_model=ChatResponse)
# def chat(
#     request: ChatRequest,
#     x_user_id: Optional[str] = Header(default=None),
# ):
#     """
#     学习版：
#     - user_id 从 X-User-Id 请求头里拿
#     - thread_id 如果前端不传，后端自动生成
#     """

#     if not x_user_id:
#         raise HTTPException(
#             status_code=400,
#             detail="请在请求头里传 X-User-Id",
#         )

#     user_id = x_user_id

#     # 如果前端没有传 thread_id，就创建一个新对话
#     client_thread_id = request.thread_id or str(uuid4())

#     # 防止不同用户用了相同 thread_id 后冲突
#     internal_thread_id = f"{user_id}:{client_thread_id}"

#     agent = get_agent_for_user(user_id)

#     config = {
#         "configurable": {
#             "thread_id": internal_thread_id,
#             "user_id": user_id,
#         }
#     }

#     result = agent.invoke(
#         {
#             "messages": [
#                 {
#                     "role": "user",
#                     "content": request.message,
#                 }
#             ]
#         },
#         config=config,
#     )

#     answer = result["messages"][-1].content

#     return ChatResponse(
#         thread_id=client_thread_id,
#         answer=answer,
#     )


from fastapi.responses import StreamingResponse
import json
from pathlib import Path    
stream_modeskills_root = Path(__file__).parent / "skills"
skills_root = Path(__file__).parent / "skills"

skills = [
    str(p)
    for p in skills_root.iterdir()  
    if p.is_dir() and (p / "SKILL.md").exists()
]
print(skills)
api_key = "sk-81e064144ebc4ee98cbcccd580a89609"  # Replace with your actual API key
import os
from openai import OpenAI

def aliyunsdk():
    client = OpenAI(
        # 若没有配置环境变量，请用百炼API Key将下行替换为：api_key="sk-xxx"
        api_key=api_key,
        base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    )
    # qwen3.7-max-preview
    # deepseek-v3.2
    # qwen3.7-max
    # qwen3.6-plus
    # glm-5.1
    # qwen3.6-max-preview
    # deepseek-v4-flash
    # deepseek-v4-pro
    # deepseek-r1-0528
    completion = client.chat.completions.create(
        # 模型列表：https://help.aliyun.com/zh/model-studio/getting-started/models
        model="glm-5",
        # model="qwen-plus",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "你是谁？"},
        ]
    )
    print(completion.model_dump_json())


from langchain_openai import ChatOpenAI
from langchain.chat_models import init_chat_model

llm = ChatOpenAI(
    model="deepseek-v4-flash",  # Your Azure deployment name
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    api_key=api_key
)


response = llm.invoke("你是谁？")
print(response.content)