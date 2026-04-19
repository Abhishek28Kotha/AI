import requests
import sys

filename = sys.argv[1]
with open(filename) as f:
    file_contents = f.read()
    
messages = [
    {"role": "system", "content": f"You are a helpful geography teacher, Also use this use this context in your response: \n\n{file_contents}"}
]




while True:
    user_input = input("\nYou: ")
    
    if user_input.lower() in ["quit", "exit"]:
        break
    
    messages.append({"role": "user", "content": user_input})
    
    response = requests.post("http://localhost:11434/api/chat", json={
        "model": "llama3.2",
        "messages": messages,
        "stream": False
    })
    
    assistant_message = response.json()["message"]["content"]
    messages.append({"role": "assistant", "content": assistant_message})
    
    print(f"\nAssistant: {assistant_message}")