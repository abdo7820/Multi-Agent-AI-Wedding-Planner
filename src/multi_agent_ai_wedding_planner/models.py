import os
from dotenv import load_dotenv
from langchain_openrouter import ChatOpenRouter

load_dotenv()

api_key = os.getenv("OPENROUTER_API_KEY")

if not api_key:
    raise ValueError(
        "OPENROUTER_API_KEY not found. Check your .env file."
    )

model = ChatOpenRouter(
    model="openai/gpt-oss-120b",
    temperature=0,
    api_key=api_key,
)

if __name__ == "__main__":
    print(model.invoke("Hello, how are you?").content)
