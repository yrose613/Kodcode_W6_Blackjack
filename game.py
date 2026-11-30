from cards import generate_deck, get_hand_total
from turns import play_player_turn, play_computer_turn


def play_game():
    print("=== Blackjack ===")

    deck = generate_deck()
    player_hand = [deck.pop(), deck.pop()]
    computer_hand = [deck.pop(), deck.pop()]

    player_total = play_player_turn(player_hand, deck)

    if player_total > 21:
        computer_total = get_hand_total(computer_hand)
    else:
        computer_total = play_computer_turn(computer_hand, deck)

    print(f"\nFinal score: You {player_total} | Computer {computer_total}")

    if player_total > 21:
        print("You went over 21. You lose!")
    elif computer_total > 21 or player_total > computer_total:
        print("You win!")
    elif player_total < computer_total:
        print("You lose!")
    else:
        print("It's a draw!")


if __name__ == "__main__":
    play_game()
