"""
Game Loop - Controller
Manages the conversation flow between the date character and player.
"""

import time

class GameLoop:
    def __init__(self, game_state, date_character, player, num_turns=5):
        self.game_state = game_state
        self.date_character = date_character
        self.player = player
        self.num_turns = num_turns

    def run(self):
        """Run the main game loop."""
        print("\n" + "="*60)
        print("☕ COFFEE SHOP ENCOUNTER ☕")
        print("="*60)
        print("\nTwo strangers cross paths at a coffee shop...")
        print(f"Let's see how the next {self.num_turns} exchanges go.\n")
        time.sleep(1)

        for turn in range(self.num_turns):
            print(f"\n--- Turn {turn + 1}/{self.num_turns} ---\n")

            # Date character speaks
            date_message = self.date_character.get_response(
                self.game_state.get_history()
            )
            self.game_state.add_message("Date", date_message)
            print(f"Date: {date_message}\n")
            time.sleep(0.5)

            # Player responds
            player_message = self.player.get_response(
                self.game_state.get_history()
            )
            self.game_state.add_message("You", player_message)
            print(f"You: {player_message}\n")
            time.sleep(0.5)

        # Closing statements
        print("\n--- Parting Ways ---\n")

        date_closing = self.date_character.get_closing(
            self.game_state.get_history()
        )
        self.game_state.add_message("Date", date_closing)
        print(f"Date: {date_closing}\n")
        time.sleep(0.5)

        player_closing = self.player.get_closing(
            self.game_state.get_history()
        )
        self.game_state.add_message("You", player_closing)
        print(f"You: {player_closing}\n")

        print("="*60)
        print("End of conversation")
        print("="*60 + "\n")
