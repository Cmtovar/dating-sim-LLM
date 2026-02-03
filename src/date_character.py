"""
Date Character - View
The LLM that plays the date character in the coffee shop.
"""

from anthropic import Anthropic

class DateCharacter:
    def __init__(self, api_key, model="claude-sonnet-4-20250514"):
        self.client = Anthropic(api_key=api_key)
        self.model = model
        self.system_prompt = """You are at a coffee shop and have just crossed paths with someone interesting.

You're starting a casual conversation - maybe you're both in line, or sitting at nearby tables, or one of you just complimented the other's book/laptop sticker/coffee order.

Choose your own personality, background, and interests. Be natural and conversational. Ask questions to get to know them. Be authentic - you might hit it off, or you might realize you're not compatible, and that's okay.

Keep responses conversational and natural (2-4 sentences typically). You're having a real conversation, not giving a monologue."""

    def get_response(self, conversation_history):
        """
        Generate the date character's next response based on conversation history.

        Args:
            conversation_history: List of dicts with 'speaker' and 'message' keys

        Returns:
            The date character's response as a string
        """
        # Convert conversation history to Claude message format
        messages = []
        for entry in conversation_history:
            if entry["speaker"] == "Date":
                messages.append({
                    "role": "assistant",
                    "content": entry["message"]
                })
            else:  # Player
                messages.append({
                    "role": "user",
                    "content": entry["message"]
                })

        # If no history, this is the opening line
        if not messages:
            messages.append({
                "role": "user",
                "content": "Start the conversation naturally. You've just crossed paths with someone at the coffee shop."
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
                    "role": "assistant",
                    "content": entry["message"]
                })
            else:
                messages.append({
                    "role": "user",
                    "content": entry["message"]
                })

        messages.append({
            "role": "user",
            "content": "The conversation is wrapping up. Say a natural goodbye or part ways. Keep it brief (1-2 sentences)."
        })

        response = self.client.messages.create(
            model=self.model,
            max_tokens=150,
            system=self.system_prompt,
            messages=messages
        )

        return response.content[0].text
