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

    game_over = False

    while not game_over:

        # Player turn
        print("\nYour Turn!")

        try:
            col = int(input("Choose a column (0-6): "))
        except ValueError:
            print("Please enter a valid number!")
            continue

        # Check if column is valid
        if col < 0 or col >= COLS:
            print("Invalid column!")
            continue

        # Drop player's piece
        if not drop_piece(board, col, PLAYER):
            print("Column is full! Try again.")
            continue

        # Display updated board
        draw_board(board)

        # Check if player wins
        if check_winner(board, PLAYER):
            print("Congratulations! You Win!")
            break

        # Check for draw
        if all(board[0][c] != 0 for c in range(COLS)):
            print("It's a Draw!")
            break

        # Computer turn
        print("\nComputer Turn!")

        # Get the best move using AI
        col = get_best_move(board)

        if col is None:
            print("It's a Draw!")
            break

        # Execute computer move
        computer_move(board, col)

        # Display updated board
        draw_board(board)

        # Check if computer wins
        if check_winner(board, COMPUTER):
            print("Computer Wins!")
            break

        # Check for draw
        if all(board[0][c] != 0 for c in range(COLS)):
            print("It's a Draw!")
            break


if __name__ == "__main__":
    start_game()
