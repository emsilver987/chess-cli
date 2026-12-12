from domain.pieces.piece import Piece
import domain.moves as moves


class Pawn(Piece):

    def __init__(self, piece_num, color, location):
        self.piece_num = piece_num
        self.color = color
        self.location = location
        self.name = "Pawn"
    
    # return in grid format
    def _get_total_legal_moves(self):
        return moves.move_adjacent_one(self.location) + moves.move_forward_one(self.location)
