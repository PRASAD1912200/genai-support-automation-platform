import streamlit as st
import json
from services.query_service import ask_question

st.title("💬 Customer Support Chatbot")

# Upload JSON
uploaded_file = st.file_uploader("Upload JSON file", type=["json"])

if uploaded_file:
    data = json.load(uploaded_file)

    st.success("✅ JSON Loaded")

    # Step 1: Select Category
    categories = list(set([item["category"] for item in data]))

    selected_category = st.selectbox(
        "Select Category",
        categories
    )

    # Step 2: User Input
    user_input = st.text_input("Ask your question")

    # Step 3: Get Answer
    if st.button("Get Answer"):
        if user_input:
            answer = ask_question(user_input, data, selected_category)

            st.write(f"📂 Category: {selected_category}")
            st.write("🤖 Answer:")
            st.success(answer)
        else:
            st.warning("⚠️ Please enter a question")