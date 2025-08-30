import streamlit as st
import google.generativeai as genai

# Directly setting the API key
api_key = "AIzaSyD3oRUhrfx3Nu0dT5Rmkqyy8-z2ZolPKCA"
genai.configure(api_key=api_key)

# Function to get a response from Gemini
def get_gemini_response(question):
    # Create a chat completion request instead of using `Completion.create()`
    response = genai.ChatCompletion.create(
        model="gemini-pro", 
        messages=[{"role": "user", "content": question}],
    )
    return response

# Initialize the Streamlit app
st.set_page_config(page_title="Q&A Demo")
st.header("Gemini Application")

input = st.text_input("Input: ", key="input")
submit = st.button("Ask the question")

# If the button is clicked
if submit:
    # Ensure there's input
    if input:
        response = get_gemini_response(input)
        
        # Display the response
        st.subheader("The Response is")
        st.write(response['choices'][0]['message']['content'].strip())  # Extracting the response content

        # Optionally, display the entire response object (for debugging or further handling)
        st.write("Full Response:")
        st.write(response)
