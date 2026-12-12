import domain.moves as moves
from domain.pieces.piece import Piece


class Queen(Piece):

    def __init__(self, piece_num, color, location):
        self.piece_num = piece_num
        self.color = color
        self.location = location
        self.name = "Queen"
    
    # return in grid format
    def _get_total_legal_moves(self):
        return moves.move_adjacent(self.location) + moves.move_vertical(self.location) + moves.move_horizontal(self.location)

