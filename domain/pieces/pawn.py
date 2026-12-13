from domain.pieces.piece import Piece
import domain.moves as moves
from domain.moves import _encode_to_arr

class Pawn(Piece):

    def __init__(self, piece_num, color, location):
        super().__init__(piece_num, color, location)
        self.location_arr = _encode_to_arr(location)
        self.name = "Pawn"
    
    # return in grid format
    def get_total_legal_moves(self):
        return moves.move_adjacent_one(self.location, self.color) + moves.move_forward_one(self.location, self.color)
