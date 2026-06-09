import streamlit as st
import requests
import json
import os

AZURE_OPENAI_ENDPOINT = "https://rahul-mok8ryyn-eastus2.openai.azure.com/openai/v1"
API_KEY = os.getenv("AZURE_OPENAI_API_KEY")
DEPLOYMENT_NAME = "Kimi-K2.5"
API_VERSION = "2024-02-15-preview"
full_url = f"{AZURE_OPENAI_ENDPOINT}openai/deployments/{DEPLOYMENT_NAME}/chat/completions?api-version={API_VERSION}"
headers = {
    "Content-Type": "application/json",
    "api-key": API_KEY
}
prompt = st.text_input("Give your prompt")
print("prompt ready")
if st.button("Submit"):
    print("inside")
    payload = {
        "messages": [
            {
                "role": "system",
                "content": "You are a Blog post generator"
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        "temperature": 0.3,
        # "max_completion_tokens": 400
    }
    url = f"{AZURE_OPENAI_ENDPOINT}openai/deployments/{DEPLOYMENT_NAME}/chat/completions?api-version={API_VERSION}"
    response = requests.post(
        url,
        headers=headers,
        json=payload
    )
    if response.status_code == 200:
        response_json = response.json()
        answer = response_json["choices"][0]["message"]["content"]
        st.write(answer)
        print(answer)
    else:
        st.error(f"Error {response.status_code}: {response.text}")