import domain.moves as moves
from domain.pieces.piece import Piece
from domain.moves import _encode_to_arr

class King(Piece):

    def __init__(self, piece_num, color, location):
        super().__init__(piece_num, color, location)
        self.location_arr = _encode_to_arr(location)
        self.name = "King"

    # return in grid format
    def get_total_legal_moves(self):
        return moves.move_around_one(self.location, self.color, self.board)
