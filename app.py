import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import os

from streamlit.runtime.state import session_state 

load_dotenv()
api_key = os.getenv("OPENROUTER_API_KEY")

model = "deepseek-chat"
system_prompt = "You are a helpful assistant."
reply = ""

st.set_page_config(
    page_title="OPENROUTER chatbot",
    page_icon="🤖",
    layout="centered",
)

st.title("OPENROUTER chatbot 🤖")
st.caption("Powered by xAI's Grok API")

with st.sidebar:
    st.header("Configuration")
    sidebar_key = st.text_input("OPENROUTER api key", value=api_key or "",type="password", placeholder="openrouter-...",
    help="Get your key from console.openrouter.com",)

if sidebar_key: 
    api_key = sidebar_key

    st.divider()
    st.caption("my api is never stored lol")

    model = st.selectbox("model",["nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free",], index=0, help="deepseek-chat is faster and cheaper, deepseek-reasoner is a little bit more powerful",)

system_promt = st.text_area("system prompt", value="You are a helpful assistant.", height=120,)
if st.button("clear conversation",use_container_width=True):
        st.session_state.message = []
        st.rerun()

if not api_key:
    st.warning("Enter your open router api key...")
    st.stop()

client = OpenAI(api_key=api_key, base_url="https://openrouter.ai/api/v1",)
if "message" not in st.session_state:
    st.session_state.message = []

for message in st.session_state.message:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if user_input := st.chat_input("message your assistant here..."):
    with st.chat_message("user"):
        st.markdown(user_input)
    st.session_state.message.append({"role": "user", "content": user_input})

    with st.chat_message("assistant"):
        
        try:
            stream = client.chat.completions.create(
                model=model,
                messages=[{"role":"system","content": system_prompt},*st.session_state.message,],
                max_tokens=1024,
                temperature=0.7,
                stream=True,
            )

            reply = st.write_stream(
                chunk.choices[0].delta.content or "" 
                for chunk in stream 
                if chunk.choices[0].delta.content

            )   
        except Exception as e:
            if "401" in str(e):
                reply = "invalid api key"
            elif "429" in str(e):
                reply = "rate limit exceeded"
            else:
                        reply = f"error: {e}"
                        st.error(reply)


st.session_state.message.append({"role": "assistant", "content":reply}) 
