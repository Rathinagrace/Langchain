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

   # LangChain — Experiments & Applied Projects

Hands-on Python notebooks and interactive applications exploring modern LangChain (`langchain-openai`, `langchain-core`, `langchain-huggingface`), LCEL pipelines, structured output parsing, and cloud deployment.

---

## Project Structure

* **`langchain.ipynb`** — Interactive learning notebook covering OpenAI & Hugging Face model initialization, role-based messaging, prompt templates, custom output parsers, and LCEL chains.
* **`app.py`** — Streamlit web application powering **Project 1: First Q&A Chatbot**.
* **`requirements.txt`** — Python dependencies (`langchain`, `openai`, `langchain-openai`, `huggingface_hub`, `python-dotenv`, `streamlit`).
* **`.env` & `.gitignore`** — Local environment variable management keeping `OPENAI_API_KEY` and `HUGGINGFACEHUB_API_TOKEN` out of version control.

---

## What We Practiced (`langchain.ipynb`)

1. **Environment & Credential Management**
   * Loaded API keys securely from a local `.env` file using `python-dotenv` (`load_dotenv()`).
2. **OpenAI Chat Models (`langchain-openai`)**
   * Initialized `ChatOpenAI` (`gpt-4o-mini` / `gpt-4.1-mini`) with custom `temperature` settings (`0.5`–`0.6`) and invoked responses using `.invoke()`.
3. **Hugging Face Integration (`langchain-huggingface` & `transformers`)**
   * Explored hosted endpoints (`HuggingFaceEndpoint`, `ChatHuggingFace`) as well as local transformer pipelines (`HuggingFacePipeline`, `AutoTokenizer`, `AutoModelForSeq2SeqLM`).
4. **Role-Tagged Conversational Messages**
   * Structured multi-turn context using `SystemMessage`, `HumanMessage`, and `AIMessage` from `langchain_core.messages`.
5. **Prompt Templates & Custom Output Parsers**
   * Built reusable `ChatPromptTemplate` instances with dynamic input variables.
   * Created custom `BaseOutputParser` subclasses (`parse()`) to transform raw model text into clean, structured outputs (such as comma-separated lists).
6. **LangChain Expression Language (LCEL)**
   * Chained components cleanly using the pipe (`|`) operator (`prompt | llm | output_parser`) alongside built-in `StrOutputParser`.

---

## Project 1: First Q&A Chatbot using Streamlit.io

### Overview
A lightweight, interactive Question & Answer web application built with **Streamlit** and **LangChain (`ChatOpenAI`)**. Users enter any natural-language prompt in a clean web UI, trigger inference on button click, and receive real-time responses powered by OpenAI's chat models.

### Key Implementation Highlights (`app.py`)
* **Modern LangChain Integration:** Uses `ChatOpenAI` (`model="gpt-4o-mini"`, `temperature=0.5`) with `.invoke()` and returns `response.content` as clean text.
* **Event-Driven Execution:** Wraps model invocation inside `if st.button("Ask the question"):` so API calls only fire when submitted by the user.
* **Streamlit Community Cloud Deployment (`share.streamlit.io`):**
  * Configured `app.py` as the main entry point with dependencies managed via `requirements.txt`.
  * Stored `OPENAI_API_KEY` securely in Streamlit Community Cloud **App Settings → Secrets** for production hosting.

### Running Locally
```bash
pip install -r requirements.txt
streamlit run app.py