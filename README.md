# Dating Simulator - Two LLM Conversation

A minimal dating simulator where two Claude LLMs have a conversation in a coffee shop setting.

## Setup

1. **Get an Anthropic API Key**
   - Go to https://console.anthropic.com/
   - Sign up or log in
   - Navigate to API Keys section
   - Create a new API key
   - Copy the key (starts with `sk-ant-...`)

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure Environment**
   ```bash
   cp .env.example .env
   # Edit .env and paste your API key
   ```

4. **Run the Simulator**
   ```bash
   python main.py
   ```

## How It Works

- Two Claude LLMs engage in a coffee shop conversation
- One LLM plays the "date character" who initiates
- The other LLM plays the "player" who responds
- Each LLM chooses its own personality and background
- They converse for 5 turns, then part ways
- Personalities may be compatible or incompatible - that's part of the fun!

## Project Structure

```
dating-sim-LLM/
├── main.py              # Entry point
├── src/
│   ├── game_state.py    # Conversation history tracking
│   ├── date_character.py # Date character LLM
│   ├── player.py        # Player LLM
│   └── game_loop.py     # Game loop controller
├── .env                 # Your API key (not tracked)
├── .env.example         # Template for .env
└── requirements.txt     # Python dependencies
```
