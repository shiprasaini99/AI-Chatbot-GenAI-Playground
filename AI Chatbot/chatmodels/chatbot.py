from dotenv import load_dotenv
load_dotenv()

from langchain.chat_models import init_chat_model
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
chat = init_chat_model("openai/gpt-oss-120b",
    model_provider="groq", max_tokens=500, temperature=0.7)

# print(chat)

print("Choose your AI mode")
print("Press 1 for Funny AI")
print("Press 2 for Sad AI")
print("Press 3 for Angry AI")
mode = input("Enter your choice (1, 2, or 3): ")
if mode == "1":
    messages = [
        SystemMessage(content="You are a funny AI assistant"),
    ]
elif mode == "2":
    messages = [
        SystemMessage(content="You are a sad AI assistant"),
    ]
elif mode == "3":
    messages = [
        SystemMessage(content="You are an angry AI assistant"),
    ]
    

while(True):
    prompt = input("You: ")
    messages.append(HumanMessage(content=prompt))
    if prompt.lower() == "exit":
        break
    response = chat.invoke(messages)
    print("Bot: ", response.content)
    messages.append(AIMessage(content=response.content))
    # Token usage
    print("\nToken Usage:")
    print("Input Tokens:", response.usage_metadata["input_tokens"])
    print("Output Tokens:", response.usage_metadata["output_tokens"])
    print("Total Tokens:", response.usage_metadata["total_tokens"])


print(messages)