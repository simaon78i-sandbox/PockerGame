import deck
def check_win(player_hand,computer_hand):
    check = check_quadraple(player_hand,computer_hand)
    if check:
        return check
    check = check_full_house(player_hand,computer_hand)
    if check:
        return check
    check = check_flash(player_hand,computer_hand)
    if check:
        return check
    check = chek_triple(player_hand,computer_hand)
    if check:
        return check
    check = check_pairs(player_hand,computer_hand)
    if check:
        return check
    check = check_pair(player_hand,computer_hand)
    if check:
        return check
    check = check_strong(player_hand,computer_hand)
    if check:
        return check

def check_strong(player_hand,computer_hand):
    player_hand = sorted(player_hand,key = lambda d:deck.convert_to_num(player_hand["num"]),reverse=True)
    comuter_hand = sorted(comuter_hand,key = lambda d:deck.convert_to_num(comuter_hand["num"]),reverse=True)
    for i in range(5):
        if deck.convert_to_num(player_hand[i]["num"]) >deck.convert_to_num(computer_hand[i]["num"]):
            return "player"
        elif  deck.convert_to_num(player_hand[i]["num"]) < deck.convert_to_num(computer_hand[i]["num"]):
            return "computer"
    return "draw"

def check_pair(player_hand,computer_hand):
    player_pair = 0
    computer_pair = 0
    for i in range(4):
        if player_hand[i]["num"] == player_hand[i+1]["num"]:
            player_pair = player_hand[i]["num"]
        if computer_hand[i]["num"] == computer_hand[i+1]["num"]:
            computer_pair = computer_hand[i]["num"]
    if player_pair == 0 and computer_pair == 0:
        return
    if deck.convert_to_num(player_pair) > deck.convert_to_num(computer_pair):
        return "player",player_pair
    if deck.convert_to_num(computer_pair) > deck.convert_to_num(player_pair):
        return "computer",computer_pair
    stronger = check_strong(player_hand,computer_hand)
    return stronger,player_pair if stronger == "player" else computer_pair

def check_pairs(player_hand,computer_hand):
    player_pairs = []
    computer_pairs = []
    for i in range(4):
        if player_hand[i]["num"] == player_hand[i+1]["num"]:
            player_pairs.append(player_hand[i]["num"])
        if computer_hand[i]["num"] == computer_hand[i+1]["num"]:
            computer_pairs.append(computer_hand[i]["num"])
    if not len(player_pairs)==2 and not len(computer_pairs)==2:
        return
    if len(player_pairs)>len(computer_pairs):
        return "player"
    elif len(player_pairs)<len(computer_pairs):
        return "computer"
    elif len(player_pairs) == len(computer_pairs):
        if deck.convert_to_num(max(player_pairs,key= lambda p : p["num"]))>deck.convert_to_num(max(computer_pairs,key= lambda p : p["num"])):
            return "player"
        elif deck.convert_to_num(max(player_pairs,key= lambda p : p["num"]))>deck.convert_to_num(max(computer_pairs,key= lambda p : p["num"])):
            return "computer"
    return check_strong(player_hand,computer_hand)

def chek_triple(player_hand,computer_hand):
    player_triple = 0
    computer_triple = 0
    for i in range(1,4):
        if player_hand[i]["num"] == player_hand[i+1]["num"] and player_hand[i]["num"] == player_hand[i-1]["num"]:
            player_triple = player_hand[i]["num"]
        if computer_hand[i]["num"] == computer_hand[i+1]["num"] and computer_hand[i]["num"] == computer_hand[i-1]["num"]:
            computer_triple = computer_hand[i]["num"]
    if player_triple == 0 and computer_triple == 0:
        return
    if deck.convert_to_num(player_pairs)>deck.convert_to_num(computer_pairs):
        return "player",player_triple
    elif deck.convert_to_num(player_pairs)>deck.convert_to_num(computer_pairs):
        return "computer",computer_triple
    stronger = check_strong(player_hand,computer_hand)
    return stronger,computer_triple if stronger == "computer" else player_triple

def check_flash(player_hand,computer_hand):
    player_shape = {val["symbol"] for val in player_hand}
    computer_shape = {val["symbol"] for val in computer_hand}
    if len(player_shape)==1 and not len(computer_shape)==1:
        return "player"
    elif len(computer_hand) == 1 and not len(player_hand) ==1:
        return "computer"
    if deck.convert_to_num(max(player_hand,key = lambda p : p["num"]))>deck.convert_to_num(max(computer_hand,key = lambda p : p["num"])):
        return "player"
    elif deck.convert_to_num(max(computer_hand,key = lambda p : p["num"]))>deck.convert_to_num(max(player_hand,key = lambda p : p["num"])):
        return "computer"
    return check_strong(player_hand,computer_hand)

def check_full_house(player_hand,computer_hand):
    is_triple = chek_triple(player_hand,computer_hand)
    is_pair = check_pair(player_hand,computer_hand)
    if is_triple[0] == "player" and  is_pair[0] == "player" and is_triple[1] != is_pair[1]:
        return "player"
    if is_triple[0] == "computer" and  is_pair[0] == "computer" and is_triple[1] != is_pair[1]:
        return "computer"
    return check_strong(player_hand,computer_hand)

def check_quadraple(player_hand,computer_hand):
    player_counter = 0,0
    computer_counter = 0,0
    for i in range(4):
        if player_hand[i]["num"] == player_hand[i+1]["num"]:
            player_counter[0]+=1
            player_counter[1] = player_hand[i]["num"]
        if computer_hand[i]["num"] == computer_hand[i+1]["num"]:
            computer_counter[0]+=1
            computer_hand[i]["num"]
    if not player_counter==4 and not computer_counter==4:
        return
    elif player_counter == 4 and not computer_counter==4:
        return "player"
    elif  computer_counter== 4 and not player_counter==4:
        return "computer"
    elif deck.convert_to_num(computer_counter[1]) >deck.convert_to_num(player_counter[1]):
        return "computer"
    elif deck.convert_to_num(player_counter[1])> deck.convert_to_num(computer_counter[1]):
        return "player"