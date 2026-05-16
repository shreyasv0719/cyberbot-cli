import datetime

print("Welcome to CyberBot!")
print("I’m here to chat, give coding tips, motivation, fun facts, and more.")
print("Type 'help' to see what you can ask me.")
print("Type 'bye' to exit.")

while True:
    user = input("You: ").lower()

    if user == "hello":
        print("CyberBot: Hi there!")

    elif user == "how are you":
        print("CyberBot: I am doing great! How about you?")

    elif user == "python":
        print("CyberBot: Python is great for AI, web development, and more.")

    elif user == "motivate me":
        print("CyberBot: Discipline beats motivation. Keep pushing forward!")

    elif user == "cybersecurity":
        print("CyberBot: Cybersecurity protects systems and networks from attacks—it's a vital skill!")

    elif user == "time":
        now = datetime.datetime.now()
        print(f"CyberBot: The current time is {now.strftime('%H:%M:%S')}.")

    elif user == "joke":
        print("CyberBot: Why don't scientists trust atoms? Because they make up everything!")

    elif user == "fun fact":
        print("CyberBot: Did you know? The Eiffel Tower can be 15 cm taller in summer due to thermal expansion!")

    elif user == "help":
        print("CyberBot: Here are some things you can ask me:")
        print("- hello")
        print("- how are you")
        print("- python")
        print("- motivate me")
        print("- cybersecurity")
        print("- time (to see the current time)")
        print("- joke (to hear a joke)")
        print("- fun fact (to hear a fun fact)")
        print("- help (to see this list again)")
        print("- bye (to exit)")

    elif user == "bye":
        print("CyberBot: Goodbye! It was nice talking to you.")
        break

    else:
        print("CyberBot: I don't understand. Type 'help' for options.")