import json

# load last 1000 game_Data
def load_games(file_path="data/games_data.json", max_records=1000):
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            plays =  json.load(f)
            if len(plays) > max_records:
                return plays[-max_records:]
            else:
                return plays
            
    except FileNotFoundError:
        print("Error File not Found.")
        return []
    except json.JSONDecodeError:
        print("Error.")
        return []
    

# generate all data game
def generate_data_game(unp_data):
    
    options = ["rock", "paper", "scissors"]
    poss_events = ["win", "lost", "draw"]

    # start data creation
    prob_start = {opt: 0 for opt in options}

    # simple event data creation
    simple_event = {
        event : {"repeat": 0 , "change": 0}
        for event in poss_events
    }

    # specific event data creation
    specific_event = {
        event : { prev: { curr : 0 for curr in options} for prev in options}
        for event in poss_events    
    }

    # general stadistics
    general_statistics = {
        "total_rounds": len(unp_data),
        "total_matches": 0,
        "win": 0,
        "lost": 0,
        "draw": 0,
    }

    for i in range(1,len(unp_data)):
        prev = unp_data[i-1]
        curr = unp_data[i]
        
        # start, for every start save the choice
        if prev['result'] == "first":
            general_statistics["total_matches"] +=1
            first_choice = curr['user']
            prob_start[f'{first_choice}'] +=1
        
        # simple event 
        elif prev['result'] == "win":
            general_statistics["win"] +=1
            if curr['user'] == prev['user']:
                simple_event["win"]["repeat"] += 1
            else:
                simple_event["win"]["change"] += 1
                
        elif prev['result'] == "lost":
            general_statistics["lost"] +=1
            if curr['user'] == prev['user']:
                simple_event["lost"]["repeat"] += 1
            else:
                simple_event["lost"]["change"] += 1
                
        elif prev['result'] == "draw":
            general_statistics["draw"] +=1
            if curr['user'] == prev['user']:
                simple_event["draw"]["repeat"] += 1
            else:
                simple_event["draw"]["change"] += 1
                
        # specific event
        event = prev["result"]            
        if event in specific_event:
            prev_choice = prev["user"]     
            curr_choice = curr["user"]
            specific_event[event][prev_choice][curr_choice] += 1
    
    return {
        "general_statistics": general_statistics,
        "prob_start": prob_start,
        "simple_event": simple_event,
        "specific_event": specific_event,
    }
            

# save data in user_data
def save_user_data(data ,arch_json: str = "data/user_data.json" ):
    try:
        with open(arch_json, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)
        print("data save")
    except Exception as e:
        print(f'Error {e}')

