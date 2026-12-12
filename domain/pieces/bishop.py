import domain.moves as moves
from domain.pieces.piece import Piece

class Bishop(Piece):

    def __init__(self, piece_num, color, location):
        self.piece_num = piece_num
        self.color = color
        self.location = location
        self.name = "Bishop"
    
    # return in grid format
    def _get_total_legal_moves(self):
        return moves.move_adjacent(self.location)

