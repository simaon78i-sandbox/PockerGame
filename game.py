import deck
import player
import wining_logic
import computer

def play_turn(player_lst,computer_lst,cards):
    print("Your hand:",end = " ")
    print(dislpay_hand(player_lst["hand"]))
    replace_choice = input("Replace up to 3 cards (Enter to keep all) > ")
    lst_invalid = []
    for choice in replace_choice.split():
        if not choice.isdigit():
            lst_invalid.append(choice)
    while len(replace_choice.split()) > 3 or len(lst_invalid)>0:
        print(replace_choice.split())
        print([(not choice.isdigit()) for choice in replace_choice.split()])
        print("Invalid choice. Enter up to 3 different positions from 1 to 5.")
        replace_choice = input("Replace up to 3 cards (Enter to keep all) > ")
    locations = tuple(replace_choice.split())
    for loc in locations:
        loc = int(loc)-1
    player_lst["hand"] = player.update_hand(cards,player_lst["hand"],locations)
    computer_lst["hand"],nums_removed = computer.update_hand(cards,computer_lst["hand"])
    print(f"Cards replaced: you {len(locations)}, computer {nums_removed}.")
    print(f"Your final hand:{dislpay_hand(player_lst["hand"])}")
    print(f"Computer hand: {dislpay_hand(computer_lst["hand"])}")
    return wining_logic.check_win(player_lst["hand"],computer_lst["hand"])



def dislpay_hand(hand):
    display = ""
    for i in range(len(hand)):
        display+=f"[{i+1}] {hand[i]["num"]}{hand[i]["symbol"]} "
    return display

def play_game():
    cards = deck.create_deck()
    name = input("enter your name please: ")
    player_lst = player.create_player(name)
    computer_lst = computer.create_computer()
    player_lst["hand"],computer_lst["hand"] = deck.give_cards(cards)
    num_rounds = 1
    computer_score = 0
    player_score = 0
    while num_rounds<11:
        print(f"Hand {num_rounds} of 10 | Score: You {player_score} - Computer {computer_score}")
        res = play_turn(player_lst,computer_lst,cards)
        if res == "player":
            print("You win the hand!")
            player_score+=1
        elif res == "computer":
            print("Computer win the hand!")
            computer_score+=1
        else:
            print("Draw")
        num_rounds+=1

    
    
if __name__ == "__main__":
    play_game()
    