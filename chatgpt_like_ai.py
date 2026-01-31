import ollama

print("🤖 ChatGPT-like AI (type 'exit' to quit)\n")

messages = []

while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        break

    messages.append({"role": "user", "content": user_input})

    response = ollama.chat(
        model="llama3",
        messages=messages
    )

    reply = response["message"]["content"]
    messages.append({"role": "assistant", "content": reply})

    print("\nAI:", reply, "\n")
