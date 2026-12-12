from moves import move_around_one
from piece import Piece


class King(Piece):

    def __init__(self):
        self.name = "King"
    
    
    # return in grid format
    def _get_total_legal_moves(self):
        return move_around_one(self.location)