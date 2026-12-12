from moves import move_leap
from piece import Piece

class Knight(Piece):
    
    # return in grid format
    def _get_total_legal_moves(self):
        return move_leap(self.location)
