Welcome to my Rock, Paper & Scissors Game

Structure
├── app.py              # Main control of the game
├── functions.py        # Helper functions and choice logic
├── process_data.py     # Data processing and statistics
├── rules.py            # Game rules
└── data/
    ├── games_data.json # Game history
    └── user_data.json  # Processed data



    Description

The particularity of this game is that it includes three difficulty levels:

-   Easy: completely random.
-   Medium: considers the player’s behavior, such as how they usually start a game and how they react after winning, drawing, or losing.
-   Hard: in addition to everything above, it analyzes both the result of the previous round (win, draw, or loss) and the player’s previous move. Based on that combination, it predicts the next move and plays the opposite choice.

The computer’s decisions are never fully deterministic — they are based on probability percentages, preventing the player from predicting the machine’s behavior.

Future improvements:

-   Improve the structure and handling of app.py.
-   Add user management, allowing the system to adapt its behavior to different players.