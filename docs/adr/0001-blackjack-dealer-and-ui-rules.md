# 0001: Blackjack dealer rule and terminal UI approach
Status: Accepted
Date: 2026-12-01
Issue: #18

## Context
The blackjack game (one player vs dealer) needs a fixed dealer rule and a terminal UI. Casinos differ on whether the dealer hits or stands on a soft 17 (an ace counted as 11, e.g. A+6). The project has no third-party dependencies and uses only the standard library.

## Decision
- The dealer stands on all 17s, including soft 17. The developer chose this when answering the issue's open questions.
- A natural blackjack pays 3:2, but there is no betting, so this only labels the win message.
- Game logic (`src/blackjack.py`) is separate from the UI (`src/blackjack_ui.py`). The UI uses ANSI colour and Unicode box-drawing card art, with no dependencies. Colour is disabled when output is not a terminal or `NO_COLOR` is set.

## Consequences
- Standing on soft 17 slightly favours the player compared with hit-on-soft-17 tables.
- Logic is testable with fixed decks and no terminal; the UI takes injectable input and output streams.
- A richer UI (curses, a library) would be a new decision and would add a dependency.
