from langchain_openai import ChatOpenAI
import os
from dotenv import load_dotenv

load_dotenv()

base_url = os.environ["base_url"]
model_name = os.environ["llm_model"]
api_key = os.environ["api_key"]


def get_client() -> ChatOpenAI:
    model = ChatOpenAI(
        base_url=base_url,
        model=model_name,
        api_key=api_key,
        temperature=0.2,
        extra_body={"reasoning": {"effort": "none"}},
    )
    return model
