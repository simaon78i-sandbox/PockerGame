import random

def create_deck():
    cards = []
    symbols = ["H","S","C","D"]
    symbol_idx = 0
    card_num = 2
    for _ in range(36):
        cards.append({"num":card_num,"symbol":symbols[symbol_idx]})
        card_num+=1
        if card_num==11:
            card_num = 2
            cards.append({"num":"J","symbol":symbols[symbol_idx]})
            cards.append({"num":"Q","symbol":symbols[symbol_idx]})
            cards.append({"num":"K","symbol":symbols[symbol_idx]})
            cards.append({"num":"A","symbol":symbols[symbol_idx]})
            symbol_idx+=1
    return shuffle_deck(cards)

def shuffle_deck(cards):
    for _ in range(1000):
        src = random.randint(0,51)
        dest = random.randint(0,51)
        while dest == src:
            dest = random.randint(0,51)
        cards[src],cards[dest] = cards[dest],cards[src]  
    return cards
         
def give_cards(cards):
    player_hand = [cards.pop() for _ in range(5)]
    computer_hand = [cards.pop() for _ in range(5)]
    return player_hand,computer_hand

def convert_to_num(num):
    if num == "J":
        return 11
    elif num == "Q":
        return 12
    elif num == "K":
        return 13
    elif num == "A":
        return 14
    return num    

        