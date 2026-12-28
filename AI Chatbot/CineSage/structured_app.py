from dotenv import load_dotenv
load_dotenv()

import streamlit as st
from langchain.chat_models import init_chat_model
from pydantic import BaseModel, Field
from typing import Optional, List

# 1. Initialize Groq LLM
chat = init_chat_model(
    "openai/gpt-oss-120b",
    model_provider="groq",
    max_tokens=500,
    temperature=0
)

# 2. Define Pydantic schema
class Product(BaseModel):
    product_name: str = Field(description="Name of the product")
    brand: Optional[str] = Field(default=None, description="Brand name")
    category: Optional[str] = Field(default=None, description="Product category")
    price: Optional[float] = Field(default=None, description="Product price")
    key_features: List[str] = Field(default_factory=list)
    rating: Optional[float] = Field(default=None, description="Customer rating")

# 3. Enable structured output
structured_chat = chat.with_structured_output(Product)

st.title("Product Information Extractor")

# 4. Input text
default_text = """Apple iPhone 16, 128GB storage.
Price: ₹69,900.
Features: 48MP camera, A18 chip, 6.1-inch display.
Rating: 4.5/5.
Available in Black and Blue."""

input_text = st.text_area("Product text", value=default_text, height=180)

if st.button("Extract"):
    # 5. Extract product information
    response = structured_chat.invoke(
        f"Extract product information from this text:\n{input_text}"
    )

    # 6. Display results
    st.code(str(response), language=None, wrap_lines=True)
    st.write("**Product Name:**", response.product_name)
    st.write("**Brand:**", response.brand)
    st.write("**Price:**", response.price)
    st.write("**Features:**", response.key_features)