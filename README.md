# Langchanin — LangChain & Hugging Face Experiments

Hands-on Python and LangChain notebooks exploring Hugging Face endpoints, local transformer pipelines, and environment-based credential management.

## Project Structure
* **Environment & Config:** Loads API tokens via `python-dotenv` from a local `.env` file (kept out of version control using `.gitignore`).
* **Hugging Face Integration:** Experiments with `langchain-huggingface` (`HuggingFaceEndpoint`, `ChatHuggingFace`, and `HuggingFacePipeline`) alongside local `transformers` (`AutoTokenizer`, `AutoModelForSeq2SeqLM`) workflows.

## Setup
1. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate