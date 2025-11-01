rules = {
    "rock":     {"rock": "draw", "paper": "lost", "scissors": "win"},
    "paper":    {"rock": "win",  "paper": "draw", "scissors": "lost"},
    "scissors": {"rock": "lost", "paper": "win",  "scissors": "draw"},
}

opposite = {
    "rock":     "paper",
    "paper":    "scissors",
    "scissors": "rock",
}

difficulty_rules = {
    "medium" : 50,
    "hard": 100
}