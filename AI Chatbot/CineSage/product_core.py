import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

st.title("Product Information Extractor")

default_text = """Apple iPhone 16, 128GB storage.
Price: ₹69,900.
Features: 48MP camera, A18 chip, 6.1-inch display.
Rating: 4.5/5.
Available in Black and Blue."""

input_text = st.text_area("Product text", value=default_text, height=180)

if st.button("Extract"):
    st.write("1. Initializing Groq model...")

    chat = init_chat_model(
        "openai/gpt-oss-120b",
        model_provider="groq",
        max_tokens=500,
        temperature=0
    )

    st.write("2. Groq model initialized!")

    product_extraction_prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            """
            You are an expert product information extraction assistant.

            Extract useful product information from the input.

            Rules:
            1. Extract only explicitly available information.
            2. Never invent product details.
            3. Identify each product separately.
            4. Use null for missing information.
            5. Return valid JSON only.

            Extract:
            product_name, brand, category, price, currency,
            key_features, specifications, rating, availability,
            product_url, description.
            """
        ),
        (
            "human",
            "Extract product information from:\n{input_text}"
        )
    ])

    st.write("3. Creating LangChain chain...")

    chain = product_extraction_prompt | chat

    st.write("4. Sending request to Groq...")

    response = chain.invoke({"input_text": input_text})

    st.write("5. Response received!")
    st.code(response.content, language="json", wrap_lines=True)