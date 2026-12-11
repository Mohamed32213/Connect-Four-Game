from board import create_board
from display_board import draw_board
from player_move import get_valid_moves
from computer_move import computer_move
from check_winner import check_winner



ROWS = 6
COLS = 7

COMPUTER = 1
PLAYER = 2

WIN_SCORE = 100000



def evaluate_window(window):

    score = 0

    computer = window.count(COMPUTER)
    opponent = window.count(PLAYER)
    empty = window.count(0)

    # Computer opportunities
    if computer == 4:
        score += 100

    elif computer == 3 and empty == 1:
        score += 10

    elif computer == 2 and empty == 2:
        score += 3

    # Opponent threats
    if opponent == 3 and empty == 1:
        score -= 80

    return score



def evaluate_board(board):

    score = 0

    # Center control
    center_array = [
        row[COLS // 2] for row in board
    ]

    score += center_array.count(COMPUTER) * 3
    score -= center_array.count(PLAYER) * 3

    # Horizontal
    for r in range(ROWS):
        for c in range(COLS - 3):

            window = [
                board[r][c],
                board[r][c+1],
                board[r][c+2],
                board[r][c+3]
            ]

            score += evaluate_window(window)

    # Vertical
    for r in range(ROWS - 3):
        for c in range(COLS):

            window = [
                board[r][c],
                board[r+1][c],
                board[r+2][c],
                board[r+3][c]
            ]

            score += evaluate_window(window)

    # Positive diagonal
    for r in range(ROWS - 3):
        for c in range(COLS - 3):

            window = [
                board[r][c],
                board[r+1][c+1],
                board[r+2][c+2],
                board[r+3][c+3]
            ]

            score += evaluate_window(window)

    # Negative diagonal
    for r in range(3, ROWS):
        for c in range(COLS - 3):

            window = [
                board[r][c],
                board[r-1][c+1],
                board[r-2][c+2],
                board[r-3][c+3]
            ]

            score += evaluate_window(window)

    return score


def minimax(board, depth, alpha, beta, is_max):

    # Check terminal states
    winner = check_winner(board)

    if winner == COMPUTER:
        return WIN_SCORE + depth

    if winner == PLAYER:
        return -WIN_SCORE - depth

    valid_moves = get_valid_moves(board)

    if not valid_moves:
        return 0  # Draw

    # Stop at maximum search depth
    if depth == 0:
        return evaluate_board(board)

    if is_max:

        best_score = float('-inf')

        for col in valid_moves:

            new_board = computer_move(
                board, col, COMPUTER
            )

            score = minimax(
                new_board,
                depth - 1,
                alpha,
                beta,
                False
            )

            best_score = max(best_score, score)

            alpha = max(alpha, best_score)

            if beta <= alpha:
                break

        return best_score

    else:

        best_score = float('inf')

        for col in valid_moves:

            new_board = computer_move(
                board, col, PLAYER
            )

            score = minimax(
                new_board,
                depth - 1,
                alpha,
                beta,
                True
            )

            best_score = min(best_score, score)

            beta = min(beta, best_score)

            if beta <= alpha:
                break

        return best_score


def get_best_move(board, depth):

    best_score = float('-inf')
    best_column = None

    alpha = float('-inf')
    beta = float('inf')

    for col in get_valid_moves(board):

        new_board = computer_move(
            board, col, COMPUTER
        )

        score = minimax(
            new_board,
            depth - 1,
            alpha,
            beta,
            False
        )

        if score > best_score:
            best_score = score
            best_column = col

        alpha = max(alpha, best_score)

    return best_column
