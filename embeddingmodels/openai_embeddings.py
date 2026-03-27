from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
import os   

load_dotenv()

embedding = OpenAIEmbeddings(
    model_name="text-embedding-3-large",
    dimensions=64    
    )

texts = ["Hello, my dog is cute", 
       "What is the capital of France?"
    ]

vectors = embedding.embed_documents(texts)
print(vectors)