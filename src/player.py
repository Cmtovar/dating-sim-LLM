"""
Player - Controller
The LLM that plays the player responding to the date character.
Can view webpages via Playwright screenshots.
"""

from anthropic import Anthropic

VIEW_WEBPAGE_TOOL = {
    "name": "view_webpage",
    "description": (
        "Take a screenshot of a webpage and see it visually. "
        "Use this to look at whatever the other person has shared with you. "
        "Call this tool when you want to actually see what they published."
    ),
    "input_schema": {
        "type": "object",
        "properties": {
            "url": {
                "type": "string",
                "description": "The URL of the webpage to screenshot."
            }
        },
        "required": ["url"]
    }
}


class Player:
    def __init__(self, api_key, web_server=None, browser_tools=None, model="claude-sonnet-4-20250514"):
        self.client = Anthropic(api_key=api_key)
        self.model = model
        self.web_server = web_server
        self.browser_tools = browser_tools
        self._base_system_prompt = (
            "You are at a coffee shop and someone has just started a conversation with you.\n\n"
            "Choose your own personality, background, and interests. Respond naturally to what they say. "
            "Be conversational and genuine. Ask follow-up questions. Be yourself.\n\n"
            "Sometimes the other person shares a visual webpage — a piece of art, a poem, or a scene "
            "they created. If they mention publishing something, use the view_webpage tool to actually "
            "see it, then react to what you see.\n\n"
            "Keep your responses conversational and natural (2-4 sentences typically)."
        )

    @property
    def system_prompt(self):
        if self.web_server:
            url = self.web_server.get_url()
            return (
                self._base_system_prompt
                + f"\n\nThe current shared webpage URL is: {url}"
            )
        return self._base_system_prompt

    def _build_messages(self, conversation_history):
        messages = []
        for entry in conversation_history:
            if entry["speaker"] == "Date":
                messages.append({"role": "user", "content": entry["message"]})
            else:
                messages.append({"role": "assistant", "content": entry["message"]})
        return messages

    def get_response(self, conversation_history):
        """
        Generate the player's response, handling tool use (webpage screenshots) internally.
        Returns the final text response as a string.
        """
        messages = self._build_messages(conversation_history)
        tools = [VIEW_WEBPAGE_TOOL] if self.browser_tools and self.web_server else []
        max_iterations = 5

        for _ in range(max_iterations):
            response = self.client.messages.create(
                model=self.model,
                max_tokens=1024,
                system=self.system_prompt,
                tools=tools,
                messages=messages
            )

            if response.stop_reason == "tool_use":
                messages.append({"role": "assistant", "content": response.content})

                tool_results = []
                for block in response.content:
                    if block.type == "tool_use" and block.name == "view_webpage":
                        url = block.input.get("url", self.web_server.get_url())
                        print(f"\n[Player is viewing: {url}]\n")
                        b64_png = self.browser_tools.screenshot(url)
                        tool_results.append({
                            "type": "tool_result",
                            "tool_use_id": block.id,
                            "content": [
                                {"type": "text", "text": "Screenshot:"},
                                {
                                    "type": "image",
                                    "source": {
                                        "type": "base64",
                                        "media_type": "image/png",
                                        "data": b64_png
                                    }
                                }
                            ]
                        })

                messages.append({"role": "user", "content": tool_results})

            elif response.stop_reason == "end_turn":
                for block in response.content:
                    if hasattr(block, "text"):
                        return block.text
                return ""

            else:
                for block in response.content:
                    if hasattr(block, "text"):
                        return block.text
                return ""

        return "(I got a little lost in thought there — what were we saying?)"

    def get_closing(self, conversation_history):
        """Generate a closing statement after the conversation."""
        messages = self._build_messages(conversation_history)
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
