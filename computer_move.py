from board import drop_piece, get_valid_moves
from ai_logic import get_best_move

COMPUTER_PIECE = 2

def computer_move(board):

    valid_moves = get_valid_moves(board)

    if not valid_moves:
        print("No available moves!")
        return None

    best_col = get_best_move(board)

    if best_col not in valid_moves:
        print("Invalid move selected by AI!")
        return None

    drop_piece(board, best_col, COMPUTER_PIECE)

    return best_col
