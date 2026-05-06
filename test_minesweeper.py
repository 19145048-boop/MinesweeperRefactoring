#Student Number: ________

import unittest

from minesweeper import boardClass


class TestboardClass(unittest.TestCase):
    def test_addMine(self):

        # Creates 10x 10 board with no mines
        board = boardClass(10, 0)

        # Add a mine at position(5, 5)
        board.addMine(5, 5)

        # Checks that all neighbouring cells have count = 1
        self.assertEqual(board.board[4][4].count, 1)
        self.assertEqual(board.board[4][5].count, 1)
        self.assertEqual(board.board[4][6].count, 1)
        self.assertEqual(board.board[5][4].count, 1)

        # Checks that the mine is correctly placed.
        self.assertEqual(board.board[5][5].is_mine, True)
        self.assertEqual(board.board[5][6].count, 1)
        self.assertEqual(board.board[6][4].count, 1)
        self.assertEqual(board.board[6][5].count, 1)
        self.assertEqual(board.board[6][6].count, 1)

    def test_get_neighbouring_coords_of(self):

        # Creates  3 x 3 board with no mines
        board = boardClass(3, 0)

        # Check neighbours for a center cell
        self.assertEqual(board.get_neighbouring_coords_of(1, 1),
                         [(0, 0), (0, 1), (0, 2), (1, 0), (1, 2), (2, 0), (2, 1), (2, 2)])

        # Check neighbours for a corner cell
        self.assertEqual(board.get_neighbouring_coords_of(0, 0),
                         [(0, 1), (1, 0), (1, 1)])

    def test_makeMove_hitMine(self):
        board = boardClass(3, 0)

        # Add a mine at position (1, 1).
        board.addMine(1, 1)

        # Make a move on the mine.
        result = board.makeMove(1, 1)

        # Expect False because a mine is hit.
        self.assertEqual(result, False)

    def test_makeMove_clear_edge(self):
        # Creates 3 x 3 board with no mines

        board = boardClass(3, 0)

        # Make a move on a corner cell (0, 0)
        result = board.makeMove(0, 0)

        # Expect True because no mine is hit
        self.assertEqual(result, True)

        # All cells should be revealed because there are no mines.
        for x in range(3):
            for y in range(3):
                self.assertEqual(board.board[x][y].is_selected, True)

    def test_str_empty_board(self):

        # Creates 2 x 2 board with no mines
        board = boardClass(2, 0)

        # Convert board to string
        result = str(board)

        # Check that row/column numbers appear
        self.assertIn("0", result)
        self.assertIn("1", result)

    def test_str_with_selection_and_mine(self):

        # Creates 2 x 2 board
        board = boardClass(2, 0)

        # Add a mine at (0, 0)
        board.addMine(0, 0)

        # Make a safe move
        board.makeMove(1, 1)

        # Convert board to string
        result = str(board)

        # Check that a number appears(neighbour count)
        self.assertIn("1", result)


if __name__ == "__main__":
    unittest.main()