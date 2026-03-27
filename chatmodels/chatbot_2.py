from dotenv import load_dotenv
import os

load_dotenv()

from langchain_mistralai import ChatMistralAI
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage

model = ChatMistralAI(model="mistral-small-2506")
messages = [
    SystemMessage(content="You are a helpful assistant."),
]

print("Chatbot is ready! Type '0' to exit.")

while True:

    prompt = input("You: ")
    messages.append(HumanMessage(content=prompt))
    if prompt == "0":
        break
    
    response = model.invoke(messages)    
    messages.append(AIMessage(content=response.content))

    print("Bot:",response.content)

print(messages)