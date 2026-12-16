
# Group B - Assignment 3: Simple Rule-Based Chatbot

print("Bot: Hello! I am a simple chatbot.")
print("Bot: Type 'bye' to exit.")

while True:

    message = input("You: ").lower().strip()

    if message == "bye":
        print("Bot: Goodbye! Have a nice day!")
        break

    elif "hello" in message or message == "hi":
        print("Bot: Hi! How can I help you?")

    elif "how are you" in message:
        print("Bot: I am fine. Thank you!")

    elif "your name" in message:
        print("Bot: I am a simple chatbot.")

    elif "what is ai" in message:
        print("Bot: AI stands for Artificial Intelligence.")

    else:
        print("Bot: Sorry, I do not understand.")


# ## B3: Rule-based chatbot

# *Idea:* match the input against fixed if-else rules.

# *Code:* while True keeps reading input. .lower().strip() removes case and extra spaces. bye breaks the loop. in checks whether a phrase appears anywhere in the message.

# *Viva:*
# - Does it learn or understand? No, it only matches patterns.
# - Limitation? hi there is not understood, because hi must match exactly. hello! works, because hello is checked with in.
# - How to improve? Add more rules, or use NLP or machine learning.
# - A famous example? ELIZA, by Joseph Weizenbaum.