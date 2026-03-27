from dotenv import load_dotenv
import os

load_dotenv()

# from langchain.chat_models import init_chat_model
# model = init_chat_model("groq:openai/gpt-oss-120b")

from langchain_mistralai import ChatMistralAI
model = ChatMistralAI(model="mistral-small-2506")


response = model.invoke("What java latest version?")
print(response)