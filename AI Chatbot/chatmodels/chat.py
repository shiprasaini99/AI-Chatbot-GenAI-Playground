from dotenv import load_dotenv
load_dotenv()

from langchain.chat_models import init_chat_model

chat = init_chat_model("openai/gpt-oss-120b",
    model_provider="groq", max_tokens=200, temperature=0.7)

# print(chat)

response = chat.invoke("Write a poem about AI")
print(response.content)
# Token usage
print("\nToken Usage:")

print("Input Tokens:", response.usage_metadata["input_tokens"])
print("Output Tokens:", response.usage_metadata["output_tokens"])
print("Total Tokens:", response.usage_metadata["total_tokens"])