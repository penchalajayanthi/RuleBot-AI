"""
=========================================
memory.py
-----------------------------------------
Stores and retrieves chatbot memory.
Currently remembers:
1. User Name
2. Chat History
=========================================
"""

class Memory:
    def __init__(self):
        # Store user's name
        self.user_name = None

        # Store conversation history
        self.chat_history = []

    def set_name(self, name):
        """Save the user's name."""
        self.user_name = name.strip().title()

    def get_name(self):
        """Return the user's name."""
        return self.user_name

    def add_chat(self, speaker, message):
        """Save each conversation."""
        self.chat_history.append({
            "speaker": speaker,
            "message": message
        })

    def show_history(self):
        """Print all previous conversations."""
        print("\n========== CHAT HISTORY ==========\n")

        if not self.chat_history:
            print("No conversation yet.")
            return

        for chat in self.chat_history:
            print(f"{chat['speaker']}: {chat['message']}")