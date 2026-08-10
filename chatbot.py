"""
=====================================================
chatbot.py

Main Application File

Connects:
✔ User Interface
✔ Memory System
✔ Chat Engine

Run this file to start RuleBot AI
=====================================================
"""


from ui import show_banner, bot, user
from memory import Memory
from engine import ChatEngine


# ---------------------------------------
# Create chatbot components
# ---------------------------------------

memory = Memory()

chatbot = ChatEngine(memory)


# ---------------------------------------
# Start Chatbot
# ---------------------------------------

show_banner()

bot("Hello! I am RuleBot AI 🤖")
bot("Type 'help' if you want to know what I can do.")


# ---------------------------------------
# Conversation Loop
# ---------------------------------------

while True:

    user_message = user()


    # Empty input handling
    if not user_message.strip():
        bot("Please type something.")
        continue


    # Exit condition
    if user_message.lower() in [
        "bye",
        "exit",
        "quit"
    ]:

        bot("Goodbye! Have a great day 😊")

        break


    # Get chatbot response

    response = chatbot.get_response(
        user_message
    )


    # Save bot message

    memory.add_chat(
        "Bot",
        response
    )


    # Display response

    bot(response)