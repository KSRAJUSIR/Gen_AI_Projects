# Frontend UI creation
import streamlit as st

# Title
st.title(" 🤖 AI SQL QUERY GENERATOR⚡")

# Description
st.write("Convert Natural Language into SQL Query Using AI")

# User Input
question = st.text_input(
    "Enter your question:",
    placeholder="show employees earning above 50000"
)

# Generate Button
generate_button = st.button("Generate SQL")

# Connect to FastAPI

import requests
if generate_button:
    response = requests.post(
        "http://127.0.0.1:8000/generate_sql",
        json={
            "question":question
        }
    )

    # Extract Response
    sql_query = response.json()["sql_query"]

    # Display Beautifully
    st.code(sql_query,language="sql")

# -----------------------*******------*******--------------------------

