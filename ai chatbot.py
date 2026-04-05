import random

print("🤖 Chatbot: Hello! Type 'bye' to exit.\n")

# Predefined responses
responses = {
    "hello": ["Hi there!", "Hello!", "Hey!"],
    "hi": ["Hi!", "Hey!", "Hello!"],
    "how are you": ["I'm fine 😊", "Doing great!", "All good!"],
    "your name": ["I am a chatbot 🤖", "You can call me ChatBot"],
    "study": ["Make a schedule 📚", "Practice daily", "Focus on concepts"],
    "college": ["College life is amazing!", "Enjoy and learn!"],
    "bye": ["Goodbye 👋", "See you soon!", "Take care!"]
}

while True:
    user_input = input("You: ").lower()

    # Exit condition
    if user_input == "bye":
        print("🤖 Chatbot:", random.choice(responses["bye"]))
        break

    found = False

    # Check for matching keywords
    for key in responses:
        if key in user_input:
            print("🤖 Chatbot:", random.choice(responses[key]))
            found = True
            break

    # Default response
    if not found:
        print("🤖 Chatbot: Sorry, I didn't understand that.")