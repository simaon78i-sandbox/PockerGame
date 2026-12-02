import wining_logic
import deck

def create_computer():
    return {"name":"computer","hand":[]}

def update_hand(deck,computer_hand):
    if wining_logic.check_flash(computer_hand,computer_hand):
        return computer_hand
    nums_lst = [deck.convert_to_num(computer_hand[i]["num"]) for i in range(5)]
    nums_to_remove = []
    for i in range(len(nums_lst)):
        if nums_lst[i] not in nums_lst[:i]+nums_lst[i+1:]:
            nums_to_remove.append(nums_lst[i])
    for num in nums_to_remove:         
        for dict_ in computer_hand:
            if dict_["num"] == num:
                dict_["num"] = deck.pop()
    return computer_hand,len(nums_to_remove)