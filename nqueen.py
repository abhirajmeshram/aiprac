# Check Safe Position
def safe(board, row, col, n):

    # Upper Column
    for i in range(row):
        if board[i][col] == 1:
            return False

    # Upper Left Diagonal
    i = row - 1
    j = col - 1

    while i >= 0 and j >= 0:

        if board[i][j] == 1:
            return False

        i -= 1
        j -= 1

    # Upper Right Diagonal
    i = row - 1
    j = col + 1

    while i >= 0 and j < n:

        if board[i][j] == 1:
            return False

        i -= 1
        j += 1

    return True


# N-Queen Function
def solve(board, row, n):

    # All Queens Placed
    if row == n:
        return True

    for col in range(n):

        if safe(board, row, col, n):

            board[row][col] = 1

            if solve(board, row + 1, n):
                return True

            # Backtrack
            board[row][col] = 0

    return False


# Board Size
n = 4

# Create Empty Board
board = []

for i in range(n):
    board.append([0] * n)

# Solve N-Queen
if solve(board, 0, n):

    print("Solution Found:\n")

    for row in board:
        print(row)

else:
    print("No Solution")