import io
import random
import sys
import unittest

sys.path.insert(0, "src")

import blackjack_ui  # noqa: E402
from blackjack import (  # noqa: E402
    DEALER_WIN,
    PLAYER_BLACKJACK,
    PLAYER_WIN,
    PUSH,
    Card,
    Game,
    hand_value,
    is_blackjack,
    new_deck,
)


def cards(*ranks):
    """Build cards from rank strings (suit is irrelevant to the rules)."""
    return [Card(r, "spades") for r in ranks]


class TestHandValue(unittest.TestCase):
    def test_number_and_face_cards(self):
        self.assertEqual(hand_value(cards("2", "9")), 11)
        self.assertEqual(hand_value(cards("K", "Q")), 20)

    def test_ace_counts_eleven_when_safe(self):
        self.assertEqual(hand_value(cards("A", "6")), 17)

    def test_ace_drops_to_one_to_avoid_bust(self):
        self.assertEqual(hand_value(cards("A", "6", "10")), 17)

    def test_multiple_aces(self):
        self.assertEqual(hand_value(cards("A", "A")), 12)
        self.assertEqual(hand_value(cards("A", "A", "9")), 21)

    def test_bust_value(self):
        self.assertEqual(hand_value(cards("10", "9", "5")), 24)

    def test_blackjack_needs_two_cards(self):
        self.assertTrue(is_blackjack(cards("A", "K")))
        self.assertFalse(is_blackjack(cards("7", "7", "7")))


class TestDeck(unittest.TestCase):
    def test_deck_has_52_unique_cards(self):
        deck = new_deck()
        self.assertEqual(len(deck), 52)
        self.assertEqual(len(set(deck)), 52)

    def test_seeded_shuffle_is_repeatable(self):
        a = Game(rng=random.Random(1))
        b = Game(rng=random.Random(1))
        self.assertEqual(a.player, b.player)
        self.assertEqual(a.dealer, b.dealer)


# Deal order is player, dealer, player, dealer, then draws.
class TestRound(unittest.TestCase):
    def test_initial_deal(self):
        game = Game(deck=cards("5", "6", "7", "8", "2"))
        self.assertEqual([c.rank for c in game.player], ["5", "7"])
        self.assertEqual([c.rank for c in game.dealer], ["6", "8"])
        self.assertTrue(game.dealer_hidden)
        self.assertFalse(game.over)

    def test_player_bust_loses_immediately(self):
        game = Game(deck=cards("10", "5", "6", "6", "10"))
        game.hit()
        self.assertEqual(game.outcome, DEALER_WIN)
        self.assertFalse(game.dealer_hidden)

    def test_dealer_draws_to_17(self):
        game = Game(deck=cards("10", "5", "9", "6", "3", "4"))
        game.stand()
        self.assertEqual(hand_value(game.dealer), 18)
        self.assertEqual(len(game.dealer), 4)  # 5+6=11, draws 3 (14), draws 4 (18)
        self.assertEqual(hand_value(game.player), 19)
        self.assertEqual(game.outcome, PLAYER_WIN)

    def test_dealer_busts_player_wins(self):
        game = Game(deck=cards("10", "10", "8", "6", "10"))
        game.stand()
        self.assertEqual(game.outcome, PLAYER_WIN)

    def test_dealer_stands_on_soft_17(self):
        # Dealer A+6 is soft 17 and must not draw.
        game = Game(deck=cards("10", "A", "8", "6", "5"))
        game.stand()
        self.assertEqual(len(game.dealer), 2)
        self.assertEqual(game.outcome, PLAYER_WIN)

    def test_higher_dealer_wins(self):
        game = Game(deck=cards("10", "10", "7", "9"))
        game.stand()
        self.assertEqual(game.outcome, DEALER_WIN)

    def test_equal_totals_push(self):
        game = Game(deck=cards("10", "10", "8", "8"))
        game.stand()
        self.assertEqual(game.outcome, PUSH)

    def test_player_blackjack(self):
        game = Game(deck=cards("A", "10", "K", "9"))
        self.assertEqual(game.outcome, PLAYER_BLACKJACK)
        self.assertTrue(game.over)

    def test_dealer_blackjack(self):
        game = Game(deck=cards("10", "A", "9", "K"))
        self.assertEqual(game.outcome, DEALER_WIN)

    def test_both_blackjack_push(self):
        game = Game(deck=cards("A", "A", "K", "K"))
        self.assertEqual(game.outcome, PUSH)

    def test_three_card_21_loses_to_dealer_blackjack(self):
        game = Game(deck=cards("5", "A", "5", "K"))
        self.assertEqual(game.outcome, DEALER_WIN)


class TestErrors(unittest.TestCase):
    def test_act_after_round_over(self):
        game = Game(deck=cards("A", "10", "K", "9"))
        with self.assertRaises(ValueError):
            game.hit()
        with self.assertRaises(ValueError):
            game.stand()

    def test_unknown_action(self):
        game = Game(deck=cards("5", "6", "7", "8"))
        with self.assertRaises(ValueError):
            game.act("fold")

    def test_empty_deck_on_deal(self):
        with self.assertRaises(ValueError):
            Game(deck=cards("5", "6", "7"))

    def test_empty_deck_on_hit(self):
        game = Game(deck=cards("2", "3", "4", "5"))
        with self.assertRaises(ValueError):
            game.hit()


class TestUI(unittest.TestCase):
    def play(self, answers, deck):
        out = io.StringIO()
        feed = iter(answers)
        outcome = blackjack_ui.play_round(
            input_fn=lambda _prompt: next(feed), out=out, color=False, deck=deck
        )
        return outcome, out.getvalue()

    def test_hides_dealer_card_until_end(self):
        deck = cards("10", "10", "8", "8")
        outcome, text = self.play(["s"], deck)
        self.assertEqual(outcome, PUSH)
        self.assertIn("(10+?)", text)
        self.assertIn("░", text)
        self.assertIn("Push", text)

    def test_invalid_answer_reprompts(self):
        outcome, text = self.play(["x", "stand"], cards("10", "10", "8", "8"))
        self.assertIn("Please type H or S.", text)
        self.assertEqual(outcome, PUSH)

    def test_hit_then_bust(self):
        outcome, text = self.play(["h"], cards("10", "5", "6", "6", "10"))
        self.assertEqual(outcome, DEALER_WIN)
        self.assertIn("Dealer wins", text)

    def test_blackjack_message(self):
        outcome, text = self.play([], cards("A", "10", "K", "9"))
        self.assertEqual(outcome, PLAYER_BLACKJACK)
        self.assertIn("BLACKJACK", text)

    def test_no_color_codes_when_disabled(self):
        _, text = self.play(["s"], cards("10", "10", "8", "8"))
        self.assertNotIn("\033[", text)

    def test_color_codes_when_enabled(self):
        art = blackjack_ui.render_cards([Card("A", "hearts")], color=True)
        self.assertIn(blackjack_ui.RED, art)

    def test_main_quits_on_eof(self):
        out = io.StringIO()

        def eof(_prompt):
            raise EOFError

        blackjack_ui.main(input_fn=eof, out=out, rng=random.Random(3))
        self.assertIn("Thanks for playing!", out.getvalue())


if __name__ == "__main__":
    unittest.main()
