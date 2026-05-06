
#Student Number: 19145048
#import random

# criticism: the prefix board is redundant
class boardSpot(object):

    def __init__(self):
      """
      Creates a new board spot.
      Each spot starts as not selected,
      not a mine, and with count 0.
      """

      self.is_selected = False
      self.is_mine = False
      self.count = 0

    def __str__(self):
      """
      Returns a string representation of the board spot.

      Returns " " if not selected
      Returns "*" if it is a mine.
      Otherwise, returns the count.
      """

      if not self.is_selected:

        return " "
      if self.is_mine:
        return "*"
      return str(self.count)