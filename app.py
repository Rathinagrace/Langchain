# Q&A Chatbot
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
import streamlit as st

load_dotenv()  # take environment variables from .env.
# we are mainly using streamlit for front end application


## Function to load OpenAI model and get response.
def get_openai_response(question):
    llm = ChatOpenAI(
        api_key=os.getenv("OPENAI_API_KEY"),
        model="gpt-4o-mini",
        temperature=0.5,
    )
    response = llm.invoke(question)
    return response.content


## initialize streamlit app
st.set_page_config(page_title="Q&A Demo")

st.header("LangChain Application")

user_input = st.text_input("Input:", key="input")
submit = st.button("Ask the question")

## If ask button is clicked
if submit:
    response = get_openai_response(user_input)
    st.subheader("The Response is")
    st.write(response)