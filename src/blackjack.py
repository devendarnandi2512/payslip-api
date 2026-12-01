"""Blackjack game logic: one player against the dealer.

No input or output happens here; see `blackjack_ui.py` for the terminal game.
Rules: one 52-card deck, the dealer stands on all 17s (including soft 17),
a natural blackjack beats a non-natural 21, no betting, splitting or doubling.
"""

import random
from collections import namedtuple

Card = namedtuple("Card", ["rank", "suit"])

RANKS = ("2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A")
SUITS = ("spades", "hearts", "diamonds", "clubs")

PLAYER_WIN = "player_win"
PLAYER_BLACKJACK = "player_blackjack"
DEALER_WIN = "dealer_win"
PUSH = "push"

DEALER_STANDS_ON = 17
TARGET = 21


def new_deck():
    """Return an ordered 52-card deck."""
    return [Card(rank, suit) for suit in SUITS for rank in RANKS]


def card_value(card):
    """Value of one card, counting an ace as 11."""
    if card.rank == "A":
        return 11
    if card.rank in ("J", "Q", "K"):
        return 10
    return int(card.rank)


def hand_value(cards):
    """Return the best total for `cards`: aces count 11 unless that would bust."""
    total = sum(card_value(c) for c in cards)
    aces = sum(1 for c in cards if c.rank == "A")
    while total > TARGET and aces:
        total -= 10
        aces -= 1
    return total


def is_blackjack(cards):
    """True for a natural: exactly two cards totalling 21."""
    return len(cards) == 2 and hand_value(cards) == TARGET


class Game:
    """One round of blackjack.

    Pass `deck` (cards are dealt from the front of the list) for a fixed
    order, or `rng` (a `random.Random`) to control shuffling. Cards are dealt
    player, dealer, player, dealer.
    """

    def __init__(self, deck=None, rng=None):
        if deck is None:
            deck = new_deck()
            (rng or random.Random()).shuffle(deck)
        else:
            deck = list(deck)
        self._deck = deck
        self.player = []
        self.dealer = []
        self.outcome = None
        for hand in (self.player, self.dealer, self.player, self.dealer):
            hand.append(self._draw())
        self._settle_naturals()

    @property
    def over(self):
        return self.outcome is not None

    @property
    def dealer_hidden(self):
        """True while the dealer's second card must stay face down."""
        return not self.over

    def _draw(self):
        if not self._deck:
            raise ValueError("the deck is empty")
        return self._deck.pop(0)

    def _require_active(self):
        if self.over:
            raise ValueError("the round is already over")

    def _settle_naturals(self):
        player_bj = is_blackjack(self.player)
        dealer_bj = is_blackjack(self.dealer)
        if player_bj and dealer_bj:
            self.outcome = PUSH
        elif player_bj:
            self.outcome = PLAYER_BLACKJACK
        elif dealer_bj:
            self.outcome = DEALER_WIN

    def hit(self):
        """Player takes a card. Going over 21 loses the round."""
        self._require_active()
        self.player.append(self._draw())
        if hand_value(self.player) > TARGET:
            self.outcome = DEALER_WIN

    def stand(self):
        """Player stops; the dealer draws to 17 and the round is settled."""
        self._require_active()
        while hand_value(self.dealer) < DEALER_STANDS_ON:
            self.dealer.append(self._draw())
        player = hand_value(self.player)
        dealer = hand_value(self.dealer)
        if dealer > TARGET or player > dealer:
            self.outcome = PLAYER_WIN
        elif player < dealer:
            self.outcome = DEALER_WIN
        else:
            self.outcome = PUSH

    def act(self, action):
        """Apply "hit" or "stand"; anything else raises ValueError."""
        if action == "hit":
            self.hit()
        elif action == "stand":
            self.stand()
        else:
            raise ValueError(f"unknown action {action!r}; use 'hit' or 'stand'")
