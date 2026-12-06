from board import create_board
from display_board import draw_board
from player_move import drop_piece
from computer_move import computer_move
from check_winner import check_winner
from ai_logic import get_best_move

ROWS = 6
COLS = 7

PLAYER = 1
COMPUTER = 2

def start_game():
    # Create the game board
    board = create_board()

    # Display the initial board
    draw_board(board)

    game_over=False

    while not game_over:
        print("\nYour Turn!")
        col = int(input("Choose a column (0-6): "))
        if col < 0 or col >= COLS:
            print("Invalid column!")
            continue
        if not drop_piece(board, col, PLAYER):
            print("Column is full! Try again.")
            continue
        draw_board(board)
        if check_winner(board, PLAYER):
            print("Congratulations! You Win!")
            game_over = True
            break
        if all(board[0][c] != 0 for c in range(COLS)):
            print("It's a Draw!")
            break
        print("Computer Turn")
        col = get_best_move(board)
        if col is None:
            print("It's a Draw!")
            break
        computer_move(board, col)
        draw_board(board)
        if check_winner(board, COMPUTER):
            print("Computer Wins!")
            break




