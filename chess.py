import pygame
import sys
from pygame.locals import *

# Initialize pygame
pygame.init()

# Constants
WIDTH, HEIGHT = 640, 640
BOARD_SIZE = 8
SQUARE_SIZE = WIDTH // BOARD_SIZE
FPS = 60

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
LIGHT_SQUARE = (240, 217, 181)
DARK_SQUARE = (181, 136, 99)
HIGHLIGHT = (247, 247, 105, 150)  # With transparency
MOVE_HIGHLIGHT = (106, 168, 79, 150)  # With transparency
CHECK_HIGHLIGHT = (240, 85, 85, 150)  # With transparency

# Set up the display
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Chess Game')
clock = pygame.time.Clock()

# Create simple piece representations
def load_pieces():
    pieces = {}
    for color in ['w', 'b']:
        for piece_type in ['p', 'r', 'n', 'b', 'q', 'k']:
            # Create a surface for the piece
            surf = pygame.Surface((SQUARE_SIZE, SQUARE_SIZE), pygame.SRCALPHA)
            
            # Draw a simple representation of the piece
            if color == 'w':
                pygame.draw.circle(surf, (255, 255, 255), (SQUARE_SIZE//2, SQUARE_SIZE//2), SQUARE_SIZE//3)
                pygame.draw.circle(surf, (0, 0, 0), (SQUARE_SIZE//2, SQUARE_SIZE//2), SQUARE_SIZE//3, 2)
            else:
                pygame.draw.circle(surf, (0, 0, 0), (SQUARE_SIZE//2, SQUARE_SIZE//2), SQUARE_SIZE//3)
                pygame.draw.circle(surf, (255, 255, 255), (SQUARE_SIZE//2, SQUARE_SIZE//2), SQUARE_SIZE//3, 2)
            
            # Add text to identify the piece
            font = pygame.font.SysFont('Arial', 20)
            text = font.render(piece_type.upper(), True, (255, 0, 0) if color == 'w' else (255, 255, 0))
            text_rect = text.get_rect(center=(SQUARE_SIZE//2, SQUARE_SIZE//2))
            surf.blit(text, text_rect)
            
            pieces[f'{color}{piece_type}'] = surf
    return pieces

# Load the pieces
pieces = load_pieces()

class ChessGame:
    def __init__(self):
        self.board = self.create_starting_board()
        self.current_player = 'w'
        self.selected_piece = None
        self.valid_moves = []
        self.move_history = []
        
    def create_starting_board(self):
        # Create the initial chess board setup
        board = [['' for _ in range(BOARD_SIZE)] for _ in range(BOARD_SIZE)]
        
        # Set up pawns
        for col in range(BOARD_SIZE):
            board[1][col] = 'bp'
            board[6][col] = 'wp'
            
        # Set up other pieces
        back_row = ['r', 'n', 'b', 'q', 'k', 'b', 'n', 'r']
        for col in range(BOARD_SIZE):
            board[0][col] = 'b' + back_row[col]
            board[7][col] = 'w' + back_row[col]
            
        return board
    
    def draw_board(self):
        # Draw the chess board
        for row in range(BOARD_SIZE):
            for col in range(BOARD_SIZE):
                color = LIGHT_SQUARE if (row + col) % 2 == 0 else DARK_SQUARE
                pygame.draw.rect(screen, color, (col * SQUARE_SIZE, row * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))
                
                # Highlight selected piece
                if self.selected_piece and self.selected_piece == (row, col):
                    highlight = pygame.Surface((SQUARE_SIZE, SQUARE_SIZE), pygame.SRCALPHA)
                    highlight.fill(HIGHLIGHT)
                    screen.blit(highlight, (col * SQUARE_SIZE, row * SQUARE_SIZE))
                
                # Highlight valid moves
                if (row, col) in self.valid_moves:
                    highlight = pygame.Surface((SQUARE_SIZE, SQUARE_SIZE), pygame.SRCALPHA)
                    highlight.fill(MOVE_HIGHLIGHT)
                    screen.blit(highlight, (col * SQUARE_SIZE, row * SQUARE_SIZE))
                
                # Draw pieces
                piece = self.board[row][col]
                if piece:
                    screen.blit(pieces[piece], (col * SQUARE_SIZE, row * SQUARE_SIZE))
    
    def handle_click(self, pos):
        col = pos[0] // SQUARE_SIZE
        row = pos[1] // SQUARE_SIZE
        
        # If a piece is already selected
        if self.selected_piece:
            selected_row, selected_col = self.selected_piece
            
            # If clicking on a valid move
            if (row, col) in self.valid_moves:
                self.make_move(selected_row, selected_col, row, col)
                self.selected_piece = None
                self.valid_moves = []
                return
            
            # If clicking on another piece of the same color
            if self.board[row][col] and self.board[row][col][0] == self.current_player:
                self.selected_piece = (row, col)
                self.valid_moves = self.get_valid_moves(row, col)
            else:
                self.selected_piece = None
                self.valid_moves = []
        else:
            # Select a piece if it's the current player's
            if self.board[row][col] and self.board[row][col][0] == self.current_player:
                self.selected_piece = (row, col)
                self.valid_moves = self.get_valid_moves(row, col)
    
    def make_move(self, start_row, start_col, end_row, end_col):
        # Record the move
        piece = self.board[start_row][start_col]
        captured = self.board[end_row][end_col]
        self.move_history.append({
            'piece': piece,
            'from': (start_row, start_col),
            'to': (end_row, end_col),
            'captured': captured
        })
        
        # Move the piece
        self.board[end_row][end_col] = piece
        self.board[start_row][start_col] = ''
        
        # Switch players
        self.current_player = 'b' if self.current_player == 'w' else 'w'
        
        # Print move information to console
        piece_name = self.get_piece_name(piece)
        print(f"{'White' if piece[0] == 'w' else 'Black'} moved {piece_name} from {self.square_to_notation(start_row, start_col)} to {self.square_to_notation(end_row, end_col)}")
        if captured:
            captured_name = self.get_piece_name(captured)
            print(f"Captured: {captured_name}")
    
    def square_to_notation(self, row, col):
        """Convert board coordinates to chess notation (e.g., e4)"""
        return f"{chr(97 + col)}{8 - row}"
    
    def get_piece_name(self, piece_code):
        """Convert piece code to full name"""
        color = "White" if piece_code[0] == 'w' else "Black"
        piece_type = piece_code[1]
        
        piece_names = {
            'p': 'Pawn',
            'r': 'Rook',
            'n': 'Knight',
            'b': 'Bishop',
            'q': 'Queen',
            'k': 'King'
        }
        
        return f"{color} {piece_names[piece_type]}"
    
    def get_valid_moves(self, row, col):
        piece = self.board[row][col]
        if not piece:
            return []
        
        color = piece[0]
        piece_type = piece[1]
        moves = []
        
        # Pawn moves
        if piece_type == 'p':
            direction = -1 if color == 'w' else 1
            
            # Move forward one square
            if 0 <= row + direction < BOARD_SIZE and not self.board[row + direction][col]:
                moves.append((row + direction, col))
                
                # Move forward two squares from starting position
                if (color == 'w' and row == 6) or (color == 'b' and row == 1):
                    if not self.board[row + 2 * direction][col]:
                        moves.append((row + 2 * direction, col))
            
            # Capture diagonally
            for c_offset in [-1, 1]:
                if 0 <= col + c_offset < BOARD_SIZE and 0 <= row + direction < BOARD_SIZE:
                    if self.board[row + direction][col + c_offset] and self.board[row + direction][col + c_offset][0] != color:
                        moves.append((row + direction, col + c_offset))
        
        # Rook moves (horizontal and vertical)
        elif piece_type == 'r':
            for dr, dc in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
                r, c = row + dr, col + dc
                while 0 <= r < BOARD_SIZE and 0 <= c < BOARD_SIZE:
                    if not self.board[r][c]:
                        moves.append((r, c))
                    else:
                        if self.board[r][c][0] != color:
                            moves.append((r, c))
                        break
                    r, c = r + dr, c + dc
        
        # Bishop moves (diagonal)
        elif piece_type == 'b':
            for dr, dc in [(1, 1), (1, -1), (-1, 1), (-1, -1)]:
                r, c = row + dr, col + dc
                while 0 <= r < BOARD_SIZE and 0 <= c < BOARD_SIZE:
                    if not self.board[r][c]:
                        moves.append((r, c))
                    else:
                        if self.board[r][c][0] != color:
                            moves.append((r, c))
                        break
                    r, c = r + dr, c + dc
        
        # Queen moves (horizontal, vertical, and diagonal)
        elif piece_type == 'q':
            for dr, dc in [(0, 1), (1, 0), (0, -1), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)]:
                r, c = row + dr, col + dc
                while 0 <= r < BOARD_SIZE and 0 <= c < BOARD_SIZE:
                    if not self.board[r][c]:
                        moves.append((r, c))
                    else:
                        if self.board[r][c][0] != color:
                            moves.append((r, c))
                        break
                    r, c = r + dr, c + dc
        
        # King moves (one square in any direction)
        elif piece_type == 'k':
            for dr in [-1, 0, 1]:
                for dc in [-1, 0, 1]:
                    if dr == 0 and dc == 0:
                        continue
                    r, c = row + dr, col + dc
                    if 0 <= r < BOARD_SIZE and 0 <= c < BOARD_SIZE:
                        if not self.board[r][c] or self.board[r][c][0] != color:
                            moves.append((r, c))
        
        # Knight moves (L-shape)
        elif piece_type == 'n':
            knight_moves = [
                (row - 2, col - 1), (row - 2, col + 1),
                (row - 1, col - 2), (row - 1, col + 2),
                (row + 1, col - 2), (row + 1, col + 2),
                (row + 2, col - 1), (row + 2, col + 1)
            ]
            for move in knight_moves:
                r, c = move
                if 0 <= r < BOARD_SIZE and 0 <= c < BOARD_SIZE:
                    if not self.board[r][c] or self.board[r][c][0] != color:
                        moves.append((r, c))
        
        return moves

# Main game loop
def main():
    game = ChessGame()
    running = True
    
    print("Chess Game Started!")
    print("Click on a piece to select it, then click on a highlighted square to move.")
    print("White moves first.")
    
    while running:
        for event in pygame.event.get():
            if event.type == QUIT:
                running = False
            elif event.type == MOUSEBUTTONDOWN:
                if event.button == 1:  # Left mouse button
                    game.handle_click(event.pos)
            elif event.type == KEYDOWN:
                if event.key == K_r:  # Reset game on 'r' key
                    game = ChessGame()
                    print("\nGame reset! White's turn.")
                elif event.key == K_u:  # Undo move on 'u' key
                    if game.move_history:
                        last_move = game.move_history.pop()
                        game.board[last_move['from'][0]][last_move['from'][1]] = last_move['piece']
                        game.board[last_move['to'][0]][last_move['to'][1]] = last_move['captured']
                        game.current_player = 'w' if game.current_player == 'b' else 'b'
                        print(f"Undid move: {game.get_piece_name(last_move['piece'])}")
        
        screen.fill(BLACK)
        game.draw_board()
        
        # Display current player
        font = pygame.font.SysFont('Arial', 24)
        player = "White" if game.current_player == 'w' else "Black"
        text = font.render(f"{player}'s turn", True, WHITE)
        screen.blit(text, (10, 10))
        
        # Display controls
        controls_text = font.render("Press 'R' to reset, 'U' to undo", True, WHITE)
        screen.blit(controls_text, (10, HEIGHT - 30))
        
        pygame.display.flip()
        clock.tick(FPS)
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()