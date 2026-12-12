from moves import move_horizontal
from moves import move_vertical
from piece import Piece

class Rook(Piece):


    def __init__(self):
        self.name = "Rook"
    
    # return in grid format
    def _get_total_legal_moves(self):
        return move_horizontal(self.location) + move_horizontal(self.location)
