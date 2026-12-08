
def player_move(board):
    while True:
        try:
            col = int(input("Choose a column (1-7): "))

            if col < 1 or col > 7:
                print("Invalid column! Choose from 1 to 7.")
                continue

            col -= 1

            valid_moves = get_valid_moves(board)

            if col not in valid_moves:
                print("This column is full! Choose another column.")
                continue

            drop_piece(board, col, 1)

            print("Your move was successful!")
            draw_board(board)

            return True

        except ValueError:
            print("Please enter a valid number.")
