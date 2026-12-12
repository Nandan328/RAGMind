from langchain_openai import ChatOpenAI
import os
from dotenv import load_dotenv

load_dotenv()

base_url = os.environ.get("BASE_URL")
model_name = os.environ.get("LLM_MODEL")
api_key = os.environ.get("API_KEY")


def get_client() -> ChatOpenAI:
    model = ChatOpenAI(
        base_url=base_url,
        model=model_name,
        api_key=api_key,
        temperature=0.2,
        extra_body={"reasoning": {"effort": "none"}},
    )
    return model
