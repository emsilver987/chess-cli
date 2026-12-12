from moves import move_adjacent
from piece import Piece

class Bishop(Piece):

    def __init__(self):
        self.name = "Bishop"
    
    # return in grid format
    def _get_total_legal_moves(self):
        return move_adjacent(self.location)

