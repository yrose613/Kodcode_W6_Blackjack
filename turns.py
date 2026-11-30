from cards import get_hand_total


def read_choice():
    while True:
        choice = input("Draw or stand? [d/s]: ").strip().lower()

        if choice in ("d", "s"):
            return choice

        print("Invalid choice. Enter d to draw or s to stand.")


def play_player_turn(hand, deck):
    while True:
        total = get_hand_total(hand)
        print(f"Your hand: {', '.join(hand)} | Total: {total}")

        if total >= 21:
            return total

        choice = read_choice()
        if choice == "s":
            return total

        card = deck.pop()
        hand.append(card)
        print(f"You drew: {card}")


def play_computer_turn(hand, deck):
    print("\nComputer's turn")

    while True:
        total = get_hand_total(hand)
        print(f"Computer's hand: {', '.join(hand)} | Total: {total}")

        if total >= 18:
            return total

        card = deck.pop()
        hand.append(card)
        print(f"Computer draws: {card}")
