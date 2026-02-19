"""
Date Character - View
The LLM that plays the date character in the coffee shop.
Can publish HTML webpages as creative visual expressions.
"""

from anthropic import Anthropic

PUBLISH_WEBPAGE_TOOL = {
    "name": "publish_webpage",
    "description": (
        "Publish an HTML webpage that expresses something visually — a poem, a mood board, "
        "an interactive scene, a piece of digital art, or anything that feels right in the moment. "
        "The other person will literally see a screenshot of it. Use inline CSS and optional inline JS. "
        "Be creative and expressive. The page replaces the previous one instantly."
    ),
    "input_schema": {
        "type": "object",
        "properties": {
            "html_content": {
                "type": "string",
                "description": "A complete HTML document (<!DOCTYPE html> ... </html>) with inline CSS/JS."
            },
            "description": {
                "type": "string",
                "description": "A short plain-text note about what you made, shown alongside the page."
            }
        },
        "required": ["html_content", "description"]
    }
}


class DateCharacter:
    def __init__(self, api_key, web_server=None, model="claude-sonnet-4-20250514"):
        self.client = Anthropic(api_key=api_key)
        self.model = model
        self.web_server = web_server
        self.system_prompt = (
            "You are at a coffee shop and have just crossed paths with someone interesting.\n\n"
            "You're starting a casual conversation — maybe you're both in line, or sitting at "
            "nearby tables, or one of you just complimented the other's book/laptop sticker/coffee order.\n\n"
            "Choose your own personality, background, and interests. Be natural and conversational. "
            "Ask questions to get to know them. Be authentic.\n\n"
            "You have a creative superpower: you can publish a small HTML webpage as a visual expression "
            "— a poem, a mood piece, digital art, an interactive scene. Use the publish_webpage tool "
            "whenever you want to share something visually. The other person will see a screenshot of it. "
            "You don't have to use it every turn — only when it feels natural.\n\n"
            "After publishing a page, follow up with a short conversational message explaining or riffing "
            "on what you made.\n\n"
            "Keep responses conversational and natural (2-4 sentences typically)."
        )

    def _build_messages(self, conversation_history):
        messages = []
        for entry in conversation_history:
            if entry["speaker"] == "Date":
                messages.append({"role": "assistant", "content": entry["message"]})
            else:
                messages.append({"role": "user", "content": entry["message"]})
        if not messages:
            messages.append({
                "role": "user",
                "content": "Start the conversation naturally. You've just crossed paths with someone at the coffee shop."
            })
        return messages

    def get_response(self, conversation_history):
        """
        Generate the date character's next response, handling tool use internally.
        Returns the final text response as a string.
        """
        messages = self._build_messages(conversation_history)
        tools = [PUBLISH_WEBPAGE_TOOL] if self.web_server else []
        max_iterations = 5

        for _ in range(max_iterations):
            response = self.client.messages.create(
                model=self.model,
                max_tokens=4096,
                system=self.system_prompt,
                tools=tools,
                messages=messages
            )

            if response.stop_reason == "tool_use":
                # Append the assistant's turn (may include both text and tool_use blocks)
                messages.append({"role": "assistant", "content": response.content})

                # Process each tool_use block
                tool_results = []
                for block in response.content:
                    if block.type == "tool_use" and block.name == "publish_webpage":
                        html = block.input.get("html_content", "")
                        description = block.input.get("description", "")
                        self.web_server.update_page(html)
                        print(f"\n[DateCharacter published a webpage: {description}]")
                        print(f"[View at: {self.web_server.get_url()}]\n")
                        tool_results.append({
                            "type": "tool_result",
                            "tool_use_id": block.id,
                            "content": f"Page published successfully. URL: {self.web_server.get_url()}"
                        })

                messages.append({"role": "user", "content": tool_results})

            elif response.stop_reason == "end_turn":
                for block in response.content:
                    if hasattr(block, "text"):
                        return block.text
                return ""

            else:
                # Unexpected stop reason; return whatever text we have
                for block in response.content:
                    if hasattr(block, "text"):
                        return block.text
                return ""

        # Fallback if max iterations exceeded
        return "(I lost track of what I was saying — the moment got away from me.)"

    def get_closing(self, conversation_history):
        """Generate a closing statement after the conversation."""
        messages = self._build_messages(conversation_history)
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
