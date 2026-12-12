import domain.moves as moves
from domain.pieces.piece import Piece
from domain.moves import _encode_to_arr

class Queen(Piece):

    def __init__(self, piece_num, color, location):
        self.piece_num = piece_num
        self.color = color
        self.location = location
        self.location_arr = _encode_to_arr(location)
        self.name = "Queen"
        self.legal_moves = []
    
    # return in grid format
    def _get_total_legal_moves(self):
        return moves.move_adjacent(self.location) + moves.move_vertical(self.location) + moves.move_horizontal(self.location)

