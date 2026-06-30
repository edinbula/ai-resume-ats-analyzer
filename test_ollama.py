from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="qwen3:4b",
    temperature=0
)

print("Sending request...")

response = llm.invoke("What is 2 + 2? Answer with one word only.")

print("Response:")
print(response.content)