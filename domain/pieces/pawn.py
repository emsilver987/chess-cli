from moves import move_forward_one
from moves import move_adjacent

class Pawn:

    def __init__(self, piece_num, color, location):
        self.piece_num = piece_num
        self.color = color
        self.location = location
    
    # return in grid format
    def _get_total_legal_moves(self):
        moves = move_adjacent(self.location)
