from dataclasses import dataclass
from typing import Dict
import random
import time


def tool(func):
    func.is_tool = True
    return func


class Agent:
    def __init__(self, name: str, description: str, tools: list):
        self.name = name
        self.description = description
        self.tools = tools


@dataclass
class GameState:
    round_number: int = 1
    user_score: int = 0
    bot_score: int = 0
    user_bomb_used: bool = False
    bot_bomb_used: bool = False
    max_rounds: int = 3
    game_over: bool = False


state = GameState()
VALID_MOVES = {"rock", "paper", "scissors", "bomb"}


@tool
def validate_move(player: str, move: str) -> Dict:
    if move not in VALID_MOVES:
        return {"valid": False, "reason": "invalid move"}
    if move == "bomb":
        if player == "user" and state.user_bomb_used:
            return {"valid": False, "reason": "bomb already used"}
        if player == "bot" and state.bot_bomb_used:
            return {"valid": False, "reason": "bomb already used"}
    return {"valid": True}


@tool
def resolve_round(user_move: str, bot_move: str) -> Dict:
    if user_move == "bomb" and bot_move == "bomb":
        return {"winner": "draw"}
    if user_move == "bomb":
        return {"winner": "user"}
    if bot_move == "bomb":
        return {"winner": "bot"}

    beats = {
        "rock": "scissors",
        "scissors": "paper",
        "paper": "rock"
    }

    if user_move == bot_move:
        return {"winner": "draw"}
    if beats[user_move] == bot_move:
        return {"winner": "user"}
    return {"winner": "bot"}


@tool
def update_game_state(user_move: str, bot_move: str, winner: str) -> Dict:
    if user_move == "bomb":
        state.user_bomb_used = True
    if bot_move == "bomb":
        state.bot_bomb_used = True

    if winner == "user":
        state.user_score += 1
    elif winner == "bot":
        state.bot_score += 1

    state.round_number += 1
    if state.round_number > state.max_rounds:
        state.game_over = True

    return {
        "round": state.round_number - 1,
        "user_score": state.user_score,
        "bot_score": state.bot_score,
        "game_over": state.game_over
    }


referee_agent = Agent(
    name="RPSPlusReferee",
    description="Rock–Paper–Scissors–Plus Referee",
    tools=[validate_move, resolve_round, update_game_state]
)


def bot_choose_move():
    if not state.bot_bomb_used and random.random() < 0.3:
        return "bomb"
    return random.choice(["rock", "paper", "scissors"])


def slow_print(text, delay=0.04):
    for c in text:
        print(c, end="", flush=True)
        time.sleep(delay)
    print()


def run_game():
    slow_print("\n🎮 Rock–Paper–Scissors–Plus")
    slow_print("Best of 3 rounds")
    slow_print("Moves → rock | paper | scissors | bomb")
    slow_print("Bomb beats everything (once per player)")
    slow_print("Invalid input wastes the round\n")

    while not state.game_over:
        slow_print(f"\n🔔 Round {state.round_number}")
        user_move = input("👉 Your move: ").strip().lower()

        check = validate_move("user", user_move)
        if not check["valid"]:
            slow_print(f"❌ {check['reason'].upper()} — round wasted")
            state.round_number += 1
            if state.round_number > state.max_rounds:
                state.game_over = True
            continue

        slow_print("🤖 Bot is thinking...")
        time.sleep(1)

        bot_move = bot_choose_move()
        validate_move("bot", bot_move)

        result = resolve_round(user_move, bot_move)
        update_game_state(user_move, bot_move, result["winner"])

        slow_print(f"🧑 You played: {user_move}")
        slow_print(f"🤖 Bot played: {bot_move}")

        if result["winner"] == "user":
            slow_print("🏆 You win this round!")
        elif result["winner"] == "bot":
            slow_print("💀 Bot wins this round!")
        else:
            slow_print("🤝 Round is a draw")

        slow_print(f"📊 Score → You: {state.user_score} | Bot: {state.bot_score}")

    slow_print("\n=== GAME OVER ===\n")

    if state.user_score > state.bot_score:
        slow_print("🎉 FINAL RESULT: YOU WIN 🔥")
    elif state.bot_score > state.user_score:
        slow_print("🤖 FINAL RESULT: BOT WINS 😈")
    else:
        slow_print("🤝 FINAL RESULT: DRAW")


if __name__ == "__main__":
    run_game()
