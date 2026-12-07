# Rule Based AI Chatbot

while True:
    user = input("You: ").lower()

    if user == "hello" or user == "hi":
        print("Bot: Hello! Welcome.")

    elif user == "how are you":
        print("Bot: I'm fine.")

    elif user == "what is your name":
        print("Bot: I am a simple chatbot.")

    elif user == "bye":
        print("Bot: Goodbye!")
        break

    else:
        print("Bot: Sorry, I don't understand.")
