import json
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from langchain.agents import create_agent


from langchain_openai import ChatOpenAI

api_key = "sk-81e064144ebc4ee98cbcccd580a89609"  # Replace with your actual API key

def get_weather(city: str) -> str:
    """Get weather for a given city."""
    return f"{city} 今天晴天，气温 25 摄氏度。"

llm = ChatOpenAI(
    model="deepseek-v4-flash",  # Your Azure deployment name
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    api_key=api_key
)



agent = create_agent(
    model=llm,
    tools=[get_weather],
)
app = FastAPI()
@app.get("/chat")
async def chat(message: str):
    async def event_generator():
        async for token, metadata in agent.astream(
            {
                "messages": [
                    {
                        "role": "user",
                        "content": message,
                    }
                ]
            },
            stream_mode="messages",
        ):
            for block in token.content_blocks:
                if block["type"] == "text":
                    payload = {
                        "type": "token",
                        "content": block["text"],
                    }

                    yield f"data: {json.dumps(payload, ensure_ascii=False)}\n\n"

        yield f"data: {json.dumps({'type': 'done'}, ensure_ascii=False)}\n\n"

    return StreamingResponse(
        event_generator(),
        media_type="text/event-stream",
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("deploy:app", host="0.0.0.0", port=8080, reload=True)# , workers=4