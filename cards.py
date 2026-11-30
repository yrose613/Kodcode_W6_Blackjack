import random

from data import RANKS


def generate_deck():
    # There is one card of each rank for each of the four suits.
    deck = list(RANKS) * 4
    random.shuffle(deck)
    return deck


def get_hand_total(hand):
    total = 0
    aces = 0

    for card in hand:
        if card == "A":
            total += 11
            aces += 1
        elif card in ("J", "Q", "K"):
            total += 10
        else:
            total += int(card)

    # Change aces from 11 to 1 until the hand fits or all aces count as 1.
    while total > 21 and aces > 0:
        total -= 10
        aces -= 1

    return total
