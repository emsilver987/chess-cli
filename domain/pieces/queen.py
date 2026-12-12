from moves import move_vertical
from moves import move_horizontal
from moves import move_adjacent
from piece import Piece


class Queen(Piece):

    def __init__(self):
        self.name = "Queen"
    
    
    # return in grid format
    def _get_total_legal_moves(self):
        return move_adjacent(self.location) + move_vertical(self.location) + move_horizontal(self.location)

