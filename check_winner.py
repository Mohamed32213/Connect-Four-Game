ROWS = 6
COLS = 7

def check_winner(board, piece):
    
    for r in range(ROWS):
        for c in range(COLS - 3):
            if (board[r][c] == piece and 
                board[r][c+1] == piece and 
                board[r][c+2] == piece and 
                board[r][c+3] == piece):
                return True

    for c in range(COLS):
        for r in range(ROWS - 3):
            if (board[r][c] == piece and 
                board[r+1][c] == piece and 
                board[r+2][c] == piece and 
                board[r+3][c] == piece):
                return True

    for r in range(ROWS - 3):
        for c in range(COLS - 3):
            if (board[r][c] == piece and 
                board[r+1][c+1] == piece and 
                board[r+2][c+2] == piece and 
                board[r+3][c+3] == piece):
                return True

    for r in range(3, ROWS):
        for c in range(COLS - 3):
            if (board[r][c] == piece and 
                board[r-1][c+1] == piece and 
                board[r-2][c+2] == piece and 
                board[r-3][c+3] == piece):
                return True

    return False


def is_draw(board):
 
    for r in range(ROWS):
        for c in range(COLS):
            if board[r][c] == 0:
                return False
    return True
