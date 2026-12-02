def create_player(name):
    return {"name":name,"hand":[]}

def update_hand(deck,player_hand,locations):
    for i in range(len(locations)):
        new_card = deck.pop()
        player_hand[i] = new_card
    return player_hand


