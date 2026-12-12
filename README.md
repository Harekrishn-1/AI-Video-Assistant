# AI Video Assistant

Transcribe a YouTube video or a local audio/video file, get a summary, action items,
decisions and open questions, and chat with the transcript (RAG).

## Setup
1. Install Python 3.10-3.13 and FFmpeg.
2. `python -m venv .venv` and activate it.
3. `pip install -r requirements.txt`
4. Copy `.env.example` to `.env` and add your API keys.

## Run
- Web app: `streamlit run app.py`
- Command line: `python main.py`

## Stack
Whisper (English), Sarvam AI (Hinglish), LangChain, Mistral, HuggingFace embeddings, ChromaDB, Streamlit.
