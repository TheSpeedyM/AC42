
import streamlit as st
from google import genai
from google.genai import types
import config 

client = genai.Client(api_key=config.GEMINI_API_KEY)

def generate_response(prompt, temperature=0.3):
    try:
        contents = [types.Content(role="user", parts=[types.Part(text=prompt)])]
        config.params = types.GenerateContentConfig(temperature=temperature)
        response = client.models.generate_content(model="gemini-2.0-flash",contents=contents,config=config.params)
        return response.text
    except Exception as e:
     
        return f"Error generating response: {str(e)}"

def setup_ui():
    st.title("AI Teaching Assistant")
    st.write("Ask any question related to your studies and get instant answers!")
    user_input = st.text_input("Enter your question here:")
    if user_input:
        st.write("You asked:", user_input)
        answer = generate_response(user_input)
        st.write("AI's answer:", answer)
    else:
        st.write("Please enter a question.")

def main():
    setup_ui()

if __name__ == "__main__":
    main()
