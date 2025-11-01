import random
from typing import Dict, Union
from rules import opposite, difficulty_rules


WeightMap = Dict[str, Union[int, float]]

# returns the difficulty chosen by the user
# compare rounds played with rules game
# calculate posible difficulty, dependes the games played
def choice_difficulty(rounds : int) -> str:
    while True:
        if rounds < difficulty_rules["medium"]:
            print(f'onky choose Easy difficulty \n\033[9m medium difficulty \033[0m need {difficulty_rules["medium"] - rounds} more rounds \n\033[9m hard difficulty \033[0m need {difficulty_rules["hard"] - rounds} more rounds')
            return "easy"
        
        elif difficulty_rules["medium"] <= rounds < difficulty_rules["hard"]:
            difficulty = input(f' Easy difficulty \n medium difficulty  \n\033[9m hard difficulty \033[0m need {difficulty_rules["hard"] - rounds} more rounds \n').lower()
            if "easy" in difficulty: return "easy"
            elif "medium" in difficulty: return "medium"
            else: print("wrong answer, try again")
            
        elif rounds >= difficulty_rules["hard"]:
            difficulty = input(f' Easy difficulty \n medium difficulty\n hard difficulty\n').lower()
            if "easy" in difficulty: return "easy"
            elif "medium" in difficulty: return "medium"
            elif "hard" in difficulty:  return "hard"
            else: print("wrong answer, try again")


# function to process user decision
def process_user_choice() -> str:
    choose = input("choose between rock(r), paper(p) or scissors(s) ").lower()
    if choose == "s" :
        user = "scissors"
    elif choose == "r":
        user = "rock"
    elif choose == "p":
        user = "paper"
    else: 
        print ("wrong answer")
        user = "wrong"    
    return user 




# 4 FUNCTIONS THAT RETURNS THE MACHINE'S DECISION DEPENDING ON THE DIFFICULTY
# make aleatory choice
def create_aleatory() -> str:
    return random.choice(["rock", "paper", "scissors"])
    
# function => take num elections => returns the best probable answer for the machines
def make_choice(dist: WeightMap) -> str:
    val = random.choices(list(dist.keys()), weights=list(dist.values()), k=1)[0]
    return opposite[val]

# simple event election, needs event & user prev choice
def simp_ev_selection(user_prev_choice : str ,event: str, user_data:dict) -> str:
    u_choice = user_data["simple_event"][event]
    dist = {user_prev_choice : u_choice["repeat"], opposite[user_prev_choice]: u_choice["change"]}
    return make_choice(dist)
    
# specific event choice
def spec_ev_selection(user_prev_choice : str ,event: str, user_data:dict) -> str:
    dist = user_data["specific_event"][event][user_prev_choice]
    return make_choice(dist)
