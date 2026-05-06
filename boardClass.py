
# Student Number: 19145048

import random
from boardSpot import boardSpot


# criticism: the suffix Class is redundant
class boardClass(object):

    # criticism: the convention of using prefix m_ to indicate method parameters is no longer used
    def __init__(self, m_boardSize, m_numMines):
        self.board = [[boardSpot() for i in range(m_boardSize)] for j in range(m_boardSize)]
        self.boardSize = m_boardSize
        self.numMines = m_numMines

        self.selectableSpots = m_boardSize * m_boardSize - m_numMines

        i = 0
        while i < m_numMines:
            x = random.randint(0, self.boardSize - 1)
            y = random.randint(0, self.boardSize - 1)
            if not self.board[x][y].is_mine:
                self.addMine(x, y)
                i += 1

    def __str__(self):
        returnString = self.create_header()
        divider = self.create_divider()

        returnString += divider

        for y in range(self.boardSize):
            returnString += str(y)
            for x in range(self.boardSize):
                returnString += " | " + str(self.board[x][y])
            returnString += " |"
            returnString += divider
        return returnString

        # returnString = " "
        # divider = "\n---"

        # for i in range(0, self.boardSize):
        #     returnString += " | " + str(i)
        #     divider += "----"
        # divider += "\n"

        # returnString += divider

        # change: -1 has been replaced with * as it is more visually attractive
        # # criticism: displaying the cell should be the responsibility of boardSpot

    def create_divider(self):
        """
        Creates a divider line for the board display.
        """
        divider = "\n---"

        for i in range(self.boardSize):
            divider += "----"
        divider += "\n"
        return divider

    def create_header(self):

        """
        Creates the column header for the board.
        Shows column index numbers at the top.

        """

        header = " "
        for i in range(self.boardSize):
            header += " | " + str(i)
        return header

    def addMine(self, x, y):

        """
        Adds a mine at coordinate(x,y).
        Increases the count of nearby cells
        if they are not mines

        """

        self.board[x][y].count = -1
        self.board[x][y].is_mine = True

        # for i in [x-1, x , x+1]:
        neighbours = self.get_neighbouring_coords_of(x, y)
        for (i, j) in neighbours:
            if not self.board[i][j].is_mine:
                self.board[i][j].count += 1

        #     is_in_range = (i >= 0 and i < self.boardSize)
        #     if is_in_range:

        #         if y-1 >= 0 and not self.board[i][y-1].is_mine:
        #             self.board[i][y-1].count += 1
        #         if y+1 < self.boardSize and not self.board[i][y+1].is_mine:
        #             self.board[i][y+1].count += 1

        # if x-1 >= 0 and not self.board[x-1][y].is_mine:
        #     self.board[x-1][y].count += 1
        # if x+1 < self.boardSize and not self.board[x+1][y].is_mine:
        #     self.board[x+1][y].count += 1

    def makeMove(self, x, y):
        """
        Makes a move at position (x, y).

        If the cell is empty, it reveals all neighbouring cells.
        Returns False if a mine is hit, otherwise True.
        """

        # change: ensure that each cell can be selected only once
        if self.board[x][y].is_selected:
            return True

        self.board[x][y].is_selected = True
        self.selectableSpots -= 1

        if self.board[x][y].is_mine:
            return False

        if self.board[x][y].count == 0:

            neighbours = self.get_neighbouring_coords_of(x, y)

            for (i, j) in neighbours:

                is_not_selected = not self.board[i][j].is_selected

                if is_not_selected:
                    self.makeMove(i, j)

                #  if not self.board[i][j].is_selected:

            # for i in range(x-1, x+2):
            #     if i >= 0 and i < self.boardSize:
            #         if y-1 >= 0 and not self.board[i][y-1].is_selected:
            #             self.makeMove(i, y-1)
            #         if y+1 < self.boardSize and not self.board[i][y+1].is_selected:
            #             self.makeMove(i, y+1)

            # if x-1 >= 0 and not self.board[x-1][y].is_selected:
            #     self.makeMove(x-1, y)

            # if x+1 < self.boardSize and not self.board[x+1][y].is_selected:
            #     self.makeMove(x+1, y)

            return True
        else:
            return True

    def hitMine(self, x, y):
        """
        Checks if the cell at (x, y) is a mine.
        Returns True if it is a mine, otherwise False.
        """
        return self.board[x][y].is_mine

    def isWinner(self):
        """
        Checks if the player has won the game.
        Returns True if all safe spots are selected.
        """

        return self.selectableSpots == 0

    def get_neighbouring_coords_of(self, x, y):
        """
        Returns all valid neighbouring coordinates around(x, y).
        Does not include the cell itself.
        """

        coords = []
        for i in [x - 1, x, x + 1]:
            for j in [y - 1, y, y + 1]:
                in_range = 0 <= i < self.boardSize and 0 <= j < self.boardSize
                is_cell_itself = i == x and j == y
                if not is_cell_itself and in_range:
                    coords.append((i, j))
        return coords
