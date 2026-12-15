def start_chatbot():

    print("==============================")
    print("     Welcome to AI Chatbot")
    print("==============================")

    name = input("Enter your name: ").strip()

    if name == "":
        name = "Friend"

    print("Chatbot: Hello", name, "! How can I help you?")

    while True:
        user = input("You: ").lower().strip()

        if user in ["exit", "bye", "quit"]:
            print("Chatbot: Goodbye! Have a nice day.")
            break

        elif user == "":
            print("Chatbot: Please enter something.")

        elif user in ["hi", "hello", "hey"]:
            print("Chatbot: Hello! How are you?")

        elif "your name" in user:
            print("Chatbot: I am your Python Chatbot.")

        elif "python" in user:
            print("Chatbot: Python is a programming language.")

        elif "ai" in user or "artificial intelligence" in user:
            print("Chatbot: AI means Artificial Intelligence.")

        elif "how are you" in user:
            print("Chatbot: I am fine! Thank you.")

        elif "thank" in user:
            print("Chatbot: You're welcome!")

        elif "goodbye" in user:
            print("Chatbot: Goodbye! Have a nice day.")
            break

        else:
            print("Chatbot: Sorry, I don't understand that.")


start_chatbot()
