
# Student Number: 19145048

# criticism: the four inputs have no validation at the moment
def get_int(text):
    """
    Gets a valid positive integer from the user.
    Keeps asking until a valid input is entered.
    """
    while True:
        try:
            count = int(input(text))
            if count < 0:
                print("Value must be positive")
                continue

            return count
        except ValueError:
            print("Invalid input")


def playGame():
    """
    Runs the main game loop.
    Handles user input, game state and win or lose conditions.
    """

    while True:
        boardSize = get_int("Choose the width of the board: ")
        if boardSize < 2:
            print("Board size must be atleast 2")
            continue

        break

    while True:
        numMines = get_int("Choose the number of mines: ")

        if numMines <= 0:
            print("Number of mines must be positive")
            continue

        if numMines >= boardSize * boardSize:
            print("Too many mines")
            continue

        break

    gameOver = False
    winner = False

    # criticism: object should not begin with capital letter
    board = boardClass(boardSize, numMines)

    while not gameOver:

        print(board)
        print("Make your move:")

        while True:

            x = get_int("x: ")
            y = get_int("y: ")

            if x < 0 or x >= boardSize or y < 0 or y >= boardSize:
                print("Out of range")
                continue

            if board.board[x][y].is_selected:
                print("Already selected")
                continue

            break

        board.makeMove(x, y)
        gameOver = board.hitMine(x, y)
        if board.isWinner() and gameOver == False:
            gameOver = True
            winner = True

    print(board)
    if winner:
        print("Congratulations, You win")
    else:
        print("You hit a mine, Game Over!")


if __name__ == "__main__":
    playGame()
from boardClass import boardClass
