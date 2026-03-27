from langchain_huggingface import HuggingFaceEmbeddings
from dotenv import load_dotenv
import os   

load_dotenv()

embedding = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"    
    )

txt = ["Hello, my dog is cute", 
       "What is the capital of France?"
       ]

vectors = embedding.embed_documents(txt)
print(vectors)
