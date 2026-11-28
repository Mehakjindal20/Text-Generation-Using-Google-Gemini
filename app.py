import os
import streamlit as st
from dotenv import load_dotenv
from pathlib import Path
from google import genai

# Load API key
env_path = Path(__file__).parent / ".env"
load_dotenv(dotenv_path=env_path)

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    st.error("Gemini API key not found. Check your .env file.")
    st.stop()

# Configure Streamlit
st.set_page_config(
    page_title="Generative AI Question Answering",
    page_icon="❓",
    layout="wide"
)

# Initialize Gemini client
client = genai.Client(api_key=api_key)

# Generate response
def gen(question):
    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=question
    )
    return response.text

# Streamlit app layout
st.title("Generative AI Question Answering")

st.markdown(
    """
    Welcome to the Generative AI Question Answering App!
    Enter your question, and let the model generate a response for you.
    """
)

# User input
input_question = st.text_input("Input your question here:")

# Submit button
submit_button = st.button("Submit")

# Generate and display response
if submit_button:
    if input_question.strip():
        with st.spinner("Generating response..."):
            try:
                response_text = gen(input_question)
                st.write("Generated Response:")
                st.write(response_text)
            except Exception as e:
                st.error(f"Error generating response: {e}")
    else:
        st.warning("Please enter a question first.")
