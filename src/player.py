"""
Player - Controller
The LLM that plays the player responding to the date character.
"""

from anthropic import Anthropic

class Player:
    def __init__(self, api_key, model="claude-sonnet-4-20250514"):
        self.client = Anthropic(api_key=api_key)
        self.model = model
        self.system_prompt = """You are at a coffee shop and someone has just started a conversation with you.

Choose your own personality, background, and interests. Respond naturally to what they say. Be conversational and genuine. Ask follow-up questions. Be yourself - you might click with this person, or you might not vibe, and that's perfectly fine.

Keep your responses conversational and natural (2-4 sentences typically). You're having a real conversation, not delivering a speech."""

    def get_response(self, conversation_history):
        """
        Generate the player's response based on conversation history.

        Args:
            conversation_history: List of dicts with 'speaker' and 'message' keys

        Returns:
            The player's response as a string
        """
        # Convert conversation history to Claude message format
        messages = []
        for entry in conversation_history:
            if entry["speaker"] == "Date":
                messages.append({
                    "role": "user",
                    "content": entry["message"]
                })
            else:  # Player
                messages.append({
                    "role": "assistant",
                    "content": entry["message"]
                })

        response = self.client.messages.create(
            model=self.model,
            max_tokens=300,
            system=self.system_prompt,
            messages=messages
        )

        return response.content[0].text

    def get_closing(self, conversation_history):
        """Generate a closing statement after the conversation."""
        messages = []
        for entry in conversation_history:
            if entry["speaker"] == "Date":
                messages.append({
                    "role": "user",
                    "content": entry["message"]
                })
            else:
                messages.append({
                    "role": "assistant",
                    "content": entry["message"]
                })

        messages.append({
            "role": "user",
            "content": "The conversation is wrapping up. Respond to their goodbye or say your own farewell. Keep it brief (1-2 sentences)."
        })

        response = self.client.messages.create(
            model=self.model,
            max_tokens=150,
            system=self.system_prompt,
            messages=messages
        )

        return response.content[0].text
