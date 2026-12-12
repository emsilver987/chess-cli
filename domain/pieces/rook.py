from moves import move_horizontal
from moves import move_vertical

class Rook:

    def __init__(self, piece_num, color, location):
        self.piece_num = piece_num
        self.color = color
        self.location = location
    
    # return in grid format
    def _get_total_legal_moves(self):
        return move_horizontal(self.location) + move_horizontal(self.location)
