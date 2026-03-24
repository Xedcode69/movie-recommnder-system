import streamlit as st
import requests
from dotenv import load_dotenv
import os

load_dotenv()

base_url = os.getenv("BASE_URL")

URL = f"{base_url}/askai"

st.set_page_config(page_title="Ask_AI")
st.title("Ask Movie AI")
st.subheader("Curious to learn? any questions related to movies!")

prompt = st.text_area("Enter your prompt here")

button = st.button("Search")

if button:
    if len(prompt) == 0:
        st.warning("Please enter a valid prompt")

    else:
        result = requests.get(URL, params={"prompt": prompt})

        if result.status_code == 200:
            data = result.json()
            st.write(data["structured_response"])
