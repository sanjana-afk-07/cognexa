print("Welcome to Kona - AI Powered Smart Automation Platform")

from ai.llm import ask_google

prompt = input("Ask Kona: ")
answer = ask_google(prompt)
print(answer)
