"""
Dating Simulator - Main Entry Point
Two Claude LLMs have a conversation in a coffee shop.
DateCharacter can publish HTML webpages; Player can screenshot and view them.
"""

import os
import subprocess
import time
from dotenv import load_dotenv
from src.game_state import GameState
from src.date_character import DateCharacter
from src.player import Player
from src.game_loop import GameLoop
from src.web_server import WebServer
from src.browser_tools import BrowserTools

def main():
    # Load environment variables
    load_dotenv()

    # Get API key
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        print("Error: ANTHROPIC_API_KEY not found in .env file")
        print("\nPlease:")
        print("1. Copy .env.example to .env")
        print("2. Add your Anthropic API key to .env")
        print("3. Get your API key from: https://console.anthropic.com/")
        return

    # Initialize components with visual web channel
    game_state = GameState()
    with WebServer() as web_server, BrowserTools() as browser_tools:
        # Open Safari to the live page automatically
        time.sleep(0.2)
        subprocess.Popen(["open", "-a", "Safari", web_server.get_url()])

        date_character = DateCharacter(api_key, web_server)
        player = Player(api_key, web_server, browser_tools)
        game_loop = GameLoop(game_state, date_character, player, num_turns=3)

        # Run the simulation
        try:
            game_loop.run()
        except KeyboardInterrupt:
            print("\n\nConversation interrupted!")
        except Exception as e:
            print(f"\nError occurred: {e}")
            print("\nMake sure your API key is valid and you have credits available.")

if __name__ == "__main__":
    main()
