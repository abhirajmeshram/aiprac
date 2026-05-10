# Store Queen Positions
board = []


# Print Chess Board
def show(n):

    for i in range(n):

        for j in range(n):

            if board[i] == j:
                print("Q", end=" ")

            else:
                print("_", end=" ")

        print()

    print()


# Check Safe Position
def safe(row, col):

    for i in range(len(board)):

        # Same Column
        if board[i] == col:
            return False

        # Same Diagonal
        if abs(board[i] - col) == abs(i - row):
            return False

    return True


# Solve N-Queen
def solve(row, n):

    # All Queens Placed
    if row == n:

        print("Solution :\n")

        show(n)

        return True

    for col in range(n):

        if safe(row, col):

            # Place Queen
            board.append(col)

            # Recursive Call
            if solve(row + 1, n):
                return True

            # Backtrack
            board.pop()

    return False


# Board Size
n = 4

print("Solving", n, "Queens Problem :\n")

# Start Solving
result = solve(0, n)

if not result:
    print("No Solution Found")
