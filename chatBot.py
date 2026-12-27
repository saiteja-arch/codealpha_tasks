
def chatbot_response(message):
    message = message.lower().strip()

    if message in ["hello", "hi", "hey"]:
        return "Hello! How can I help you?"

    elif message == "how are you":
        return "I am fine! Thank you for asking."

    elif message == "what is your name":
        return "I am a simple Python chatbot."

    elif message == "what can you do":
        return "I can answer basic predefined questions."

    elif message == "thank you":
        return "You're welcome!"

    elif message == "bye":
        return "Goodbye! Have a nice day!"

    else:
        return "Sorry, I don't understand that."

print("Chatbot: Hello! Start chatting with me.")
print("Type 'bye' to end the conversation.")

while True:
    user_message = input("You: ")
    response = chatbot_response(user_message)

    print("Chatbot:", response)

    if user_message.lower().strip() == "bye":
        break
