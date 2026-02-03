"""
Dating Simulator - Main Entry Point
Two Claude LLMs have a conversation in a coffee shop.
"""

import os
from dotenv import load_dotenv
from src.game_state import GameState
from src.date_character import DateCharacter
from src.player import Player
from src.game_loop import GameLoop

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

    # Initialize components
    game_state = GameState()
    date_character = DateCharacter(api_key)
    player = Player(api_key)
    game_loop = GameLoop(game_state, date_character, player, num_turns=5)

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
