from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
import os
load_dotenv()

llm = init_chat_model(
    model="auto:default",
    api_key=os.environ.get("FREE_LLM_API_KEY"),
    base_url=os.environ.get("BASE_URL"),
    model_provider="openai",)

