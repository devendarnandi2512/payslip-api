"""Terminal interface for blackjack: ASCII cards, colour and a prompt loop.

Run with `python src/blackjack_ui.py`. Colour is used only when output is a
terminal and NO_COLOR is not set.
"""

import os
import sys

from blackjack import (
    DEALER_WIN,
    PLAYER_BLACKJACK,
    PLAYER_WIN,
    PUSH,
    Game,
    hand_value,
)

SUIT_SYMBOLS = {"spades": "♠", "hearts": "♥", "diamonds": "♦", "clubs": "♣"}
RED_SUITS = ("hearts", "diamonds")

RESET, BOLD, DIM = "\033[0m", "\033[1m", "\033[2m"
RED, GREEN, YELLOW, CYAN = "\033[31m", "\033[32m", "\033[33m", "\033[36m"

MESSAGES = {
    PLAYER_BLACKJACK: ("BLACKJACK! You win 3:2.", GREEN),
    PLAYER_WIN: ("You win!", GREEN),
    DEALER_WIN: ("Dealer wins.", RED),
    PUSH: ("Push: it's a tie.", YELLOW),
}


def use_color(stream):
    return stream.isatty() and "NO_COLOR" not in os.environ


def paint(text, *codes, color=True):
    return f"{''.join(codes)}{text}{RESET}" if color and codes else text


def render_cards(cards, hidden_index=None, color=True):
    """Return ASCII art for a row of cards; `hidden_index` is drawn face down."""
    rows = [""] * 7
    for i, card in enumerate(cards):
        if i == hidden_index:
            art = ["┌─────────┐"] + ["│░░░░░░░░░│"] * 5 + ["└─────────┘"]
            art = [paint(line, CYAN, color=color) for line in art]
        else:
            symbol = SUIT_SYMBOLS[card.suit]
            tint = (RED,) if card.suit in RED_SUITS else ()
            art = [
                "┌─────────┐",
                f"│{card.rank:<2}       │",
                "│         │",
                f"│    {symbol}    │",
                "│         │",
                f"│       {card.rank:>2}│",
                "└─────────┘",
            ]
            art = [paint(line, *tint, color=color) for line in art]
        rows = [f"{row}{line} " for row, line in zip(rows, art)]
    return "\n".join(rows)


def render_table(game, color=True):
    """Return the whole table as text, hiding the dealer's hole card mid-round."""
    hidden = 1 if game.dealer_hidden else None
    dealer_total = (
        hand_value(game.dealer[:1]) if game.dealer_hidden else hand_value(game.dealer)
    )
    dealer_label = f"{dealer_total}{'+?' if game.dealer_hidden else ''}"
    lines = [
        paint("═" * 44, DIM, color=color),
        paint(f" DEALER  ({dealer_label})", BOLD, color=color),
        render_cards(game.dealer, hidden_index=hidden, color=color),
        "",
        paint(f" YOU  ({hand_value(game.player)})", BOLD, color=color),
        render_cards(game.player, color=color),
        paint("═" * 44, DIM, color=color),
    ]
    return "\n".join(lines)


def ask_action(input_fn, out):
    """Prompt until the player types a valid action; return "hit" or "stand"."""
    while True:
        answer = input_fn("[H]it or [S]tand? ").strip().lower()
        if answer in ("h", "hit"):
            return "hit"
        if answer in ("s", "stand"):
            return "stand"
        print("Please type H or S.", file=out)


def play_round(input_fn=input, out=sys.stdout, color=True, rng=None, deck=None):
    """Play one round and return the outcome."""
    game = Game(deck=deck, rng=rng)
    while not game.over:
        print(render_table(game, color), file=out)
        game.act(ask_action(input_fn, out))
    print(render_table(game, color), file=out)
    message, tint = MESSAGES[game.outcome]
    print(paint(f"\n  {message}\n", BOLD, tint, color=color), file=out)
    return game.outcome


def main(input_fn=input, out=sys.stdout, rng=None):
    color = use_color(out)
    score = {PLAYER_WIN: 0, DEALER_WIN: 0, PUSH: 0}
    print(paint("\n  ♠ ♥  BLACKJACK  ♦ ♣\n  Dealer stands on 17.\n", BOLD, color=color), file=out)
    try:
        while True:
            outcome = play_round(input_fn, out, color, rng)
            score[PLAYER_WIN if outcome == PLAYER_BLACKJACK else outcome] += 1
            print(
                f"Score: you {score[PLAYER_WIN]}, dealer {score[DEALER_WIN]}, "
                f"pushes {score[PUSH]}",
                file=out,
            )
            if input_fn("Play again? [Y/n] ").strip().lower() in ("n", "no"):
                break
    except (EOFError, KeyboardInterrupt):
        print(file=out)
    print("Thanks for playing!", file=out)


if __name__ == "__main__":
    main()
