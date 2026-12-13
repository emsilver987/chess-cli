from domain.moves import _encode_to_arr
from domain.pieces.piece import Piece
import domain.moves as moves

class Rook(Piece):

    def __init__(self, piece_num, color, location):
        super().__init__(piece_num, color, location)
        self.location_arr = _encode_to_arr(location)
        self.name = "Rook"

    # return in grid format
    def get_total_legal_moves(self):
        return moves.move_horizontal(self.location, self.color,self.board) + moves.move_horizontal(self.location, self.color, self.board)