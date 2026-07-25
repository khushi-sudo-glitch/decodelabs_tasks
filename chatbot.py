# Rule-Based AI Chatbot


print("🤖 Welcome to the Rule-Based AI Chatbot!")
print("Type 'exit', 'bye', or 'quit' to end the chat.")


while True:
    user = input("\nYou: ").lower().strip()

    # Exit commands
    if user in ["exit", "bye", "quit"]:
        print("Bot: Goodbye! Have a great day! 😊")
        break

    # Greetings
    elif user in ["hi", "hello", "hey", "good morning", "good evening"]:
        print("Bot: Hello! How can I help you today?")

    # Asking name
    elif "your name" in user:
        print("Bot: I am a simple Rule-Based AI Chatbot.")

    # Asking about chatbot
    elif "how are you" in user:
        print("Bot: I'm doing great! Thanks for asking.")

    # Asking time
    elif "time" in user:
        from datetime import datetime
        print("Bot: Current time is", datetime.now().strftime("%I:%M %p"))

    # Asking date
    elif "date" in user:
        from datetime import datetime
        print("Bot: Today's date is", datetime.now().strftime("%d-%m-%Y"))

    # Help
    elif "help" in user:
        print("Bot: I can respond to greetings, tell the time, date, and answer a few basic questions.")

    # Thanks
    elif "thank" in user:
        print("Bot: You're welcome! 😊")

    # Default response
    else:
        print("Bot: Sorry, I don't understand that. Please try another question.")