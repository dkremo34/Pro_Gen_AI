# Pro_Gen_AI - AI-Powered Chatbot and Embeddings

A comprehensive AI project featuring multiple chatbot implementations and embedding models using LangChain, Streamlit, and HuggingFace.

## Project Structure

```
Pro_Gen_AI/
├── chatmodels/
│   ├── chat.py                      # Base chat model
│   ├── huggingface.py              # HuggingFace chat implementation
│   ├── local_model_hugging.py      # Local HuggingFace model (TinyLlama)
│   └── UIchatbot.py                # Streamlit UI chatbot application
├── embeddingmodels/
│   ├── huggingface_embedding.py    # HuggingFace embeddings
│   └── openai_embeddings.py        # OpenAI embeddings
├── test.py                         # Testing file
├── requirments.txt                 # Python dependencies
└── readme.md                       # This file
```

## Installation

### Requirements
- Python 3.14+
- pip or uv package manager

### Setup Instructions

1. **Install Dependencies**
   ```bash
   pip install uv
   uv venv
   source .venv/Scripts/activate
   ```
2. 
   ```bash
   pip install -r requirments.txt
   ```

3. **Key Packages Installed**
   - langchain & langchain-core
   - langchain-community
   - langchain-openai
   - langchain-huggingface
   - sentence-transformers
   - transformers
   - torch
   - streamlit
   - python-dotenv
   - faiss-cpu
   - tiktoken

4. **Environment Variables**
   Create a `.env` file in the project root with:
   ```
   OPENAI_API_KEY=your_api_key_here
   ```

## Running the Streamlit UI Chatbot

### Command
```bash
C:\Users\dkrem\AppData\Local\Python\pythoncore-3.14-64\python.exe -m streamlit run .\chatmodels\UIchatbot.py
```

Or simply:
```bash
python -m streamlit run .\chatmodels\UIchatbot.py
```
or simply:
```
C:\Users\dkrem\AppData\Local\Python\pythoncore-3.14-64\python.exe -m streamlit run .\chatmodels\UIchatbot.py
```

The app will open at `http://localhost:8501`

## Available Models

### Chat Models
- **HuggingFace Pipeline**: TinyLlama-1.1B-Chat-v1.0
- **OpenAI Integration**: GPT models via LangChain

### Embedding Models
- **Sentence Transformers**: all-MiniLM-L6-v2
- **OpenAI Embeddings**: text-embedding-3-large

## Features

✓ Multiple LLM backends (HuggingFace, OpenAI)
✓ Embedding generation with SentenceTransformers and OpenAI
✓ Streamlit web UI for interactive chatbot
✓ Local and API-based model support
✓ Vector database integration (FAISS)# Pro_Gen_AI
