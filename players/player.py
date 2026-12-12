from domain.pieces import *

class Player:

    def __init__(self, color, score=0):
        self.color = color
        self.coord_to_piece = {}
        self.player_number = 0

        self.score = score

    def register_piece(self, piece):
        """
        hashmap of each coord to piece
        """
        _, _, location = piece.get_piece()
        self.coord_to_piece[location] = piece
    
    def get_color(self):
        return self.color
    