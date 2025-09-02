Chess Game with Pygame
A complete chess game implementation using Pygame and Python. This application features a graphical chess board with all standard pieces, move validation, and game mechanics.

Features
Graphical Interface: Visual chess board with piece representations

Complete Rules: All standard chess rules implemented

Piece Movement: Valid moves highlighted for selected pieces

Turn Management: Alternates between white and black players

Move History: Track and undo moves

Controls: Reset game and undo functionality

Installation
Prerequisites
Python 3.6 or higher

Pip package manager

Steps
Create a virtual environment (recommended):

bash
python3 -m venv chess_env
source chess_env/bin/activate
Install Pygame:

bash
pip install pygame
If you encounter download issues, try using a mirror:

bash
pip install pygame -i https://pypi.tuna.tsinghua.edu.cn/simple/
Download the game:

bash
git clone <repository-url>
cd chess-game
Or create a new file called chess_game.py and copy the code into it.

How to Play
Run the game:

bash
python chess_game.py
Game Controls:

Click on a piece to select it (valid moves will be highlighted in green)

Click on a highlighted square to move the selected piece

Press 'R' to reset the game

Press 'U' to undo the last move

Piece Representations:

Pieces are represented by circles with letters:

P: Pawn

R: Rook

N: Knight

B: Bishop

Q: Queen

K: King

White pieces have white circles with black text

Black pieces have black circles with yellow text

Game Rules
The game follows standard chess rules:

Pawns move forward one square (two on first move), capture diagonally

Rooks move horizontally and vertically

Knights move in L-shapes

Bishops move diagonally

Queens combine rook and bishop movement

Kings move one square in any direction

Turns alternate between white and black

Only valid moves are allowed

File Structure
text
chess-game/
├── chess_game.py      # Main game file
├── README.md          # This file
└── requirements.txt   # Python dependencies
Requirements
The game requires:

Python 3.6+

Pygame 2.0+

Troubleshooting
Installation Issues
If you encounter issues installing Pygame:

On Ubuntu/Debian systems, you might need to install dependencies first:

bash
sudo apt update
sudo apt install python3-dev python3-pip python3-venv
If pip times out, use a different mirror:

bash
pip install pygame -i https://mirrors.aliyun.com/pypi/simple/
For other systems, refer to the Pygame installation guide

Running the Game
If the game doesn't start:

Ensure you're in the virtual environment (if using one)

Check that Pygame installed correctly: python -m pygame --version

Verify Python version: python --version

Customization
You can customize the game by:

Changing colors in the constants section

Modifying piece representations in the load_pieces() function

Adjusting board size by changing WIDTH, HEIGHT, and BOARD_SIZE

Future Enhancements
Potential improvements for future versions:

Add proper chess piece images instead of text representations

Implement check and checkmate detection

Add castling and en passant moves

Include a game clock/timer

Add save/load game functionality

Implement AI opponent

License
This project is open source and available under the MIT License.

Contributing
Contributions are welcome! Please feel free to submit a Pull Request.