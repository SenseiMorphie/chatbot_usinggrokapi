import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import os 

load_dotenv()
api_key = os.getenv("GROK_API_KEY")

st.set_page_config(
    page_title="Grok chatbot",
    page_icon="🤖",
    layout="centered",
)

st.title("")