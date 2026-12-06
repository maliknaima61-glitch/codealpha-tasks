def get_reply(message):
    message = message.lower().strip()

    if message in ["hello", "hi"]:
        return "Hi!"
    elif message == "how are you":
        return "I'm fine, thanks!"
    elif message == "what is your name":
        return "I am a simple Python chatbot."
    elif message == "bye":
        return "Goodbye!"
    else:
        return "Sorry, I don't understand that."


print("Chatbot started. Type 'bye' to exit.")

while True:
    user = input("You: ")
    reply = get_reply(user)
    print("Bot:", reply)

    if user.lower().strip() == "bye":
        break
