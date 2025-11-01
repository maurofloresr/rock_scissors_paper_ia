import json
import os
from functions import create_aleatory,make_choice, simp_ev_selection, spec_ev_selection, choice_difficulty, process_user_choice
from process_data import load_games, generate_data_game, save_user_data
from rules import rules

# first use functions from module process_data to create all the user_data from games_data
def start_game():
    raw_plays = load_games("data/games_data.json", max_records=1000)
    user_data = generate_data_game(raw_plays)
    save_user_data(user_data, "data/user_data.json")
    return user_data


user_data = start_game()

# set values before start
user_points = 0
machine_points = 0
game_result = 0
games = []
this_game = { "result": 0 , "machine": 0, "user": 0 }


print("\033[1m\033[4m Welcome to the Rock, paper & scissors Game \033[0m")
print("\033[1mchoose you difficulty level \033[0m \n")


difficulty = choice_difficulty(user_data["general_statistics"]["total_rounds"])


while machine_points < 5 and user_points < 5:
    
    # get the user choice 
    user = process_user_choice() 
    if user == "wrong":continue
    
    # get machine choice & result in case of first game
    if user_points == 0 and machine_points == 0: 
        game_result = "first"
        machine = create_aleatory() if difficulty == "easy" else make_choice(user_data["prob_start"])
    else:
        if difficulty == "easy":
            machine = create_aleatory()
        elif difficulty == "medium":
            machine = simp_ev_selection(user_prev_choice, game_result, user_data)
        elif difficulty == "hard":
            machine = spec_ev_selection(user_prev_choice, game_result, user_data)
            
    # needs to reset the user_prev_choice afert use it in machine election
    # in first game is not necessary 
    user_prev_choice = user
    
    # print must be before create game_result
    #       in case first game => is create before
    #       else => result depends of previus game
    this_game = {"result": game_result, "machine": machine, "user": user}
    games.append(this_game)

    # save game_result after save for next game & print mach result
    game_result = rules[user][machine]
    if game_result == "win":
        print("you win")
        user_points +=1 
    elif game_result == "lost":
        print("you lost")
        machine_points +=1 
    elif game_result == "draw":
        print("you draw")

    
# save game / save data in user_data
def save_game(games, file_path="data/games_data.json"):
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)
            if not isinstance(data, list):
                data = []
    except (FileNotFoundError, json.JSONDecodeError):
        data = []

    data.extend(games)

    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
        

save_game(games)