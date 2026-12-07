
def get_player_column(board):
    while True:
        try:
            col = int(input("Choose a column (1-7): "))

            if col < 1 or col > 7:
                print("Invalid column! Choose from 1 to 7.")
                continue

            col -= 1

            if board[0][col] != 0:
                print("This column is full! Choose another column.")
                continue

            return col

        except ValueError:
            print("Please enter a valid number.")
