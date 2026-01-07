# Rock–Paper–Scissors–Plus AI Referee

## Overview
This project implements a minimal AI referee chatbot for a modified Rock–Paper–Scissors game using **Google ADK**.  
The bot enforces rules, tracks state across turns, validates inputs, and automatically ends the game after 3 rounds.

---

## State Model
Game state is stored in a `GameState` dataclass:
- `round_number`
- `user_score`, `bot_score`
- `user_bomb_used`, `bot_bomb_used`
- `game_over`

State is held in memory and mutated only via ADK tools.

---

## Agent & Tool Design
A single ADK agent (`RPSPlusReferee`) orchestrates the game.

Explicit tools:
- `validate_move`: Ensures move validity and bomb constraints
- `resolve_round`: Determines winner based on game rules
- `update_game_state`: Mutates round count, scores, and bomb usage

This cleanly separates:
- **Intent understanding** → move parsing
- **Game logic** → tools
- **Response generation** → agent output

---

## Tradeoffs
- Bot move logic is deterministic for clarity
- CLI-based loop instead of UI
- No persistence beyond runtime (as required)

---

## Future Improvements
- Smarter bot strategy
- Structured JSON responses instead of print output
- Multi-agent separation (referee vs player)
- Replay or reset support

---

## How to Run
```bash
python rps_plus_referee.py
