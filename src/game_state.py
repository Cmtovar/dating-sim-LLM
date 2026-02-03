"""
Game State - Model
Tracks the conversation history between the two LLMs.
"""

class GameState:
    def __init__(self):
        self.conversation = []

    def add_message(self, speaker, message):
        """Add a message to the conversation history."""
        self.conversation.append({
            "speaker": speaker,
            "message": message
        })

    def get_history(self):
        """Get the full conversation history."""
        return self.conversation

    def get_formatted_history(self):
        """Get conversation history formatted as a string."""
        history = []
        for entry in self.conversation:
            speaker = entry["speaker"]
            message = entry["message"]
            history.append(f"{speaker}: {message}")
        return "\n".join(history)

    def print_conversation(self):
        """Print the entire conversation."""
        print("\n" + "="*60)
        print("COFFEE SHOP CONVERSATION")
        print("="*60 + "\n")
        for entry in self.conversation:
            speaker = entry["speaker"]
            message = entry["message"]
            print(f"{speaker}: {message}\n")
        print("="*60 + "\n")
