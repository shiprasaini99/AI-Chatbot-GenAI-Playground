from transformers import pipeline

from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline

# 1. Load Hugging Face model locally

pipe = pipeline(
    "text-generation",
    model="Qwen/Qwen2.5-0.5B-Instruct",
    max_new_tokens=200,
    temperature=0.7,
)

# 2. Wrap pipeline with LangChain

llm = HuggingFacePipeline(pipeline=pipe)

# 3. Convert into chat model
chat_model = ChatHuggingFace(llm=llm)

# 4. Invoke model
response = chat_model.invoke("what is RAG?")
print(response.content)