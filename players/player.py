from re import L
from domain.pieces import *

class Player:

    def __init__(self, color, score=0):
        self.color = color
        self.coord_to_piece = {}

        self.score = score


    def register_piece(self, piece):
        """
        hashmap of each coord to piece for a color
        """
        _, _, location = piece.get_piece()
        self.coord_to_piece[location] = piece

