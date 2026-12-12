from domain.pieces.piece import Piece
import domain.moves as moves
from domain.moves import _encode_to_arr
from domain.board import Board


class Pawn(Piece):

    def __init__(self, piece_num, color, location):
        self.piece_num = piece_num
        self.color = color
        self.location = location
        self.location_arr = _encode_to_arr(location)
        self.name = "Pawn"
        self.legal_moves = []
    
    # return in grid format
    def _get_total_legal_moves(self):
        return moves.move_adjacent_one(self.location) + moves.move_forward_one(self.location)
    
    def get_legal_moves(self, board):
        all_moves = self._get_total_legal_moves()
        legal = []

        for move in all_moves:
            if board.board[move] == "":
                legal.append(move)
            elif board.board[move].color != self.color:
                legal.append(move)
        
        return legal
