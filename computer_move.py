from board import drop_piece, get_valid_moves
from ai_logic import get_best_move

# Computer's piece (Yellow)
COMPUTER_PIECE = 2

def computer_move(board):

    # Step 1: Get all available columns
    valid_moves = get_valid_moves(board)

    # Step 2: Check if there are available moves
    if not valid_moves:
        print("No available moves!")
        return None

    # Step 3: Ask AI to choose the best column
    best_col = get_best_move(board)

    # Step 4: Make sure the chosen column is valid
    if best_col not in valid_moves:
        print("Invalid move selected by AI!")
        return None

    # Step 5: Place the computer's piece
    drop_piece(board, best_col, COMPUTER_PIECE)

    # Step 6: Return the selected column
    return best_col
