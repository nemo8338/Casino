import pytest
from project import Card, Deck, check_hand, interpret_score, compare_score

# "♥️", "♦️", "♠️", "♣️"

############ Testing Deck Class ############
def test_Deck_flush():
    assert Deck([Card(1, "♥️"), Card(3, "♥️"), Card(5, "♥️"), Card(7, "♥️"), Card(9, "♥️")]).flush() == 1
    assert Deck([Card(2, "♥️"), Card(3, "♥️"), Card(5, "♥️"), Card(7, "♥️"), Card(9, "♥️")]).flush() == 9
    assert Deck([Card(1, "♥️"), Card(3, "♠️"), Card(5, "♥️"), Card(7, "♥️"), Card(9, "♥️")]).flush() == 0


def test_Deck_matching():
    assert Deck([Card(1, "♥️"), Card(1, "♥️"), Card(5, "♥️"), Card(7, "♥️"), Card(9, "♥️")]).matching(2) == 1
    assert Deck([Card(1, "♥️"), Card(1, "♥️"), Card(5, "♥️"), Card(7, "♥️"), Card(9, "♥️")]).matching(3) == 0
    assert Deck([Card(1, "♥️"), Card(1, "♥️"), Card(5, "♥️"), Card(5, "♥️"), Card(5, "♥️")]).matching(2) == 1
    assert Deck([Card(1, "♥️"), Card(1, "♥️"), Card(5, "♥️"), Card(5, "♥️"), Card(5, "♥️")]).matching(3) == 5
    assert Deck([Card(1, "♥️"), Card(1, "♥️"), Card(1, "♥️"), Card(7, "♥️"), Card(9, "♥️")]).matching(2) == 0
    assert Deck([Card(1, "♥️"), Card(7, "♥️"), Card(7, "♥️"), Card(7, "♥️"), Card(9, "♥️")]).matching(3) == 7
    assert Deck([Card(2, "♥️"), Card(2, "♥️"), Card(5, "♥️"), Card(2, "♥️"), Card(2, "♥️")]).matching(4) == 2
    assert Deck([Card(1, "♥️"), Card(1, "♥️"), Card(2, "♥️"), Card(1, "♥️"), Card(2, "♥️")]).matching(4) == 0
    assert Deck([Card(1, "♥️"), Card(1, "♥️"), Card(5, "♥️"), Card(5, "♥️"), Card(9, "♥️")]).matching(2,2) == [1, 5]
    assert Deck([Card(1, "♥️"), Card(1, "♥️"), Card(5, "♥️"), Card(7, "♥️"), Card(9, "♥️")]).matching(2,2) == 0


def test_Deck_straight():
    assert Deck([Card(1, "♥️"), Card(2, "♥️"), Card(3, "♥️"), Card(4, "♥️"), Card(5, "♥️")]).straight() == 5
    assert Deck([Card(1, "♥️"), Card(2, "♥️"), Card(3, "♥️"), Card(4, "♥️"), Card(6, "♥️")]).straight() == 0
    assert Deck([Card(9, "♥️"), Card(10, "♥️"), Card(11, "♥️"), Card(12, "♥️"), Card(13, "♥️")]).straight() == 13
    assert Deck([Card(1, "♥️"), Card(10, "♥️"), Card(11, "♥️"), Card(12, "♥️"), Card(13, "♥️")]).straight() == 1
    assert Deck([Card(2, "♥️"), Card(10, "♥️"), Card(11, "♥️"), Card(12, "♥️"), Card(13, "♥️")]).straight() == 0


############ Testing Custom Functions ############
def test_check_hand():
    assert check_hand(Deck([Card(1, "♥️"), Card(10, "♥️"), Card(11, "♥️"), Card(12, "♥️"), Card(13, "♥️")])) == (10, 1, 1)
    assert check_hand(Deck([Card(9, "♥️"), Card(10, "♥️"), Card(11, "♥️"), Card(12, "♥️"), Card(13, "♥️")])) == (9, 13, 13)
    assert check_hand(Deck([Card(2, "♠️"), Card(2, "♥️"), Card(5, "♥️"), Card(2, "♥️"), Card(2, "♥️")])) == (8, 2, 5)
    assert check_hand(Deck([Card(2, "♠️"), Card(2, "♥️"), Card(2, "♥️"), Card(5, "♥️"), Card(5, "♥️")])) == (7, 2, 5, 5)
    assert check_hand(Deck([Card(2, "♥️"), Card(4, "♥️"), Card(6, "♥️"), Card(8, "♥️"), Card(10, "♥️")])) == (6, 10, 10)
    assert check_hand(Deck([Card(2, "♠️"), Card(3, "♥️"), Card(4, "♥️"), Card(5, "♥️"), Card(6, "♥️")])) == (5, 6, 6)
    assert check_hand(Deck([Card(2, "♠️"), Card(4, "♥️"), Card(4, "♥️"), Card(4, "♥️"), Card(6, "♥️")])) == (4, 4, 6)
    assert check_hand(Deck([Card(2, "♠️"), Card(2, "♥️"), Card(4, "♥️"), Card(4, "♥️"), Card(6, "♥️")])) == (3, 4, 2, 6)
    assert check_hand(Deck([Card(2, "♠️"), Card(2, "♥️"), Card(4, "♥️"), Card(5, "♥️"), Card(6, "♥️")])) == (2, 2, 6)
    assert check_hand(Deck([Card(2, "♠️"), Card(3, "♥️"), Card(4, "♥️"), Card(6, "♥️"), Card(7, "♥️")])) == (1, 7)


def test_interpret_score():
    assert interpret_score((10, 1, 1), (7, 2, 5, 5)) == "Your best hand was a royal flush, and the dealer's best hand was a full house with 2s and 5s."
    assert interpret_score((5, 6, 6), (4, 4, 6)) == "Your best hand was a straight with the highest card being a 6, and the dealer's best hand was a three of a kind of 4s."
    assert interpret_score((1, 7), (1, 12)) == "Your best hand was a highcard 7, and the dealer's best hand was a highcard Queen."
    assert interpret_score((5, 6, 1), (5, 6, 9)) == "Your best hand was a straight with the highest card being a 6 with a determining highcard of Ace, and the dealer's best hand was a straight with the highest card being a 6 with a determining highcard of 9."
    assert interpret_score((5, 6, 8), (5, 6, 8)) == "Your best hand was a straight with the highest card being a 6 with a highcard of 8, and the dealer's best hand was a straight with the highest card being a 6 with a highcard of 8."


def test_compare_score():
    assert compare_score((10, 1, 1), (7, 2, 5, 5)) == (10, 1, 1)
    assert compare_score((5, 6, 6), (4, 4, 6)) == (5, 6, 6)
    assert compare_score((1, 7), (1, 9)) == (1, 9)
    assert compare_score((5, 6, 8), (5, 6, 9)) == (5, 6, 9)
    assert compare_score((5, 6, 8), (5, 6, 8)) == 0
