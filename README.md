CHESS-LIVE

A Chess game allowing for player v player and player v ai. Unlike most other systems using minimax I opted for a MCTS approach, with the AI iterating more and more times, depending on the difficulty chosen by the user.

DESIGN

Overview


My game is going to be a chess game that contains AI. It will have 2 variants: player v player, player v AI.

For player v AI

It will contain AIs of differing difficulty. It will use tkinter python for game logic and OOP. As the user plays the AI, the AI will evaluate the position to decide which move to play.


Key algorithms

During a chess game many algorithms will need to take place.

AI algorithm

Selection: choose a random move within reason (i.e. does not hang a piece or seriously worsen our position based on set parameters)

Expansion: Using this formula
it assigns a value as to how likely that move is to be the right move, i.e. the move the tree wants to explore.

Wi: number of winning positions reached after i moves.

Ni: the number of simulations considered after making the i-th move

c: The exploration constant in my case equal to the square root of 2



Simulation:

Using  the formulas below, it evaluates how good the position is after that move and many other moves, playing out different combinations of AI moves and the human’s possible responses.

score += material + king_safety + centre_control * 0.1 + safetyscore * 0.03 + movesafety + king attack

tanh (score/ 4.0) (so the evaluation sits between -1 and 1).

This then iterates X number of times.

Backpropagation:

It goes back and updates each move's value. Every time it updates, it is more likely to choose moves with higher scores and disregards moves that are barely visited/have low scores.

EXTRA POINTS
The biggets imporvemnt to the AIs was incroporating piece square tables. Without them the king would wander early in the game and the knights would be on the rim. This addition let the AI know that the pieces are stronger in certain positions.
disregards low scores/ones that haven't been visited.

