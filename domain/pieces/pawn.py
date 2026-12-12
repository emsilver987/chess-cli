from moves import move_forward_one
from moves import move_adjacent_one
from piece import Piece


class Pawn(Piece):

    def __init__(self):
        self.name = "Pawn"
    
    
    # return in grid format
    def _get_total_legal_moves(self):
        return move_adjacent_one(self.location) + move_forward_one(self.location)
