from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langchain.chat_models import init_chat_model

def get_weather(city: str) -> str:
    """Get weather for a given city."""
    return f"{city} 今天晴天，气温 25 摄氏度。"


api_key = "sk-81e064144ebc4ee98cbcccd580a89609"  # Replace with your actual API key


llm = ChatOpenAI(
    model="deepseek-v4-flash",  # Your Azure deployment name
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    api_key=api_key
)


agent = create_agent(
    model=llm,
    tools=[get_weather],
)
# for chunk in agent.stream(
#     {
#         "messages": [
#             {
#                 "role": "user",
#                 "content": "上海天气怎么样？"
#             }
#         ]
#     },
#     stream_mode="updates",
# ):
#     print(chunk)

for token, metadata in agent.stream(
    {
        "messages": [
            {
                "role": "user",
                "content": "写一首关于春天的短诗"
            }
        ]
    },
    stream_mode="messages",
):
    print(token, metadata)
    if token.content:
        print(token.content, end="", flush=True)


# for chunk in agent.stream(
#     {
#         "messages": [
#             {
#                 "role": "user",
#                 "content": "上海天气怎么样？"
#             }
#         ]
#     },
#     stream_mode="values",
# ):
#     print(chunk)


# for chunk in agent.stream(
#     {
#         "messages": [
#             {
#                 "role": "user",
#                 "content": "上海天气怎么样？"
#             }
#         ]
#     },
#     stream_mode="values",
# ):
#     latest_message = chunk["messages"][-1]
#     latest_message.pretty_print()
input_data = {
    "messages": [
        {
            "role": "user",
            "content": "上海天气怎么样？"
        }
    ]
}
for state in agent.stream(input_data, stream_mode="values"):
    messages = state["messages"]
    # 直接用完整 messages 刷新 UI
    print(messages)  # 这里可以替换为你的 UI 更新逻辑


from fastapi import FastAPI
from fastapi.responses import StreamingResponse
import time

app = FastAPI()


@app.get("/demo")
def demo():
    def event_generator():
        yield "第一段\n"
        time.sleep(1)

        yield "第二段\n"
        time.sleep(1)

        yield "第三段\n"

    return StreamingResponse(
        event_generator(),
        media_type="text/plain",
    )