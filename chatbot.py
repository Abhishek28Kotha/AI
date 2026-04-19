import requests

messages = [
    {"role": "system", "content": "You are a helpful coding tutor. Keep answers short and use simple examples."}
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