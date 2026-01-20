import streamlit as st
from agent import get_response

st.set_page_config(page_title="Technical Support Agent", layout="centered")

st.title("Technical Support Agent")
st.write("Technical questions only (code, errors, CLI, environment issues).")

user_input = st.text_area("Enter your technical question:", height=150)

if st.button("Get Answer"):
    if not user_input.strip():
        st.warning("Please enter a technical question.")
    else:
        response_box = st.empty()
        full_response = ""

        with st.spinner("Thinking..."):
            for token in get_response(user_input):
                full_response += token
                response_box.markdown(full_response)
