from domain.pieces.pawn import Pawn
from domain.pieces.rook import Rook
from domain.pieces.bishop import Bishop
from domain.pieces.king import King
from domain.pieces.knight import Knight
from domain.pieces.queen import Queen
from domain.pieces.piece import Piece
from players.player import Player

class Board:

    def __init__(self, white, black):
        self.white = white
        self.black = black
        self.board = {
            "a1": Rook(1, self.white, "a1"), "b1": Knight(1, self.white, "b1"), "c1": Bishop(1, self.white, "c1"), "d1": Queen(1, self.white, "d1"), "e1": King(1, self.white, "e1"), "f1": Bishop(2, self.white, "f1"), "g1": Knight(2, self.white, "g1"), "h1": Rook(2, self.white, "h1"),
            "a2": Pawn(1, self.white, "a2"), "b2": Pawn(2, self.white, "b2"), "c2": Pawn(3, self.white, "c2"), "d2": Pawn(4, self.white, "d2"), "e2": Pawn(5,self.white, "e2"), "f2": Pawn(6, self.white, "f2"), "g2": Pawn(7, self.white, "g2"), "h2": Pawn(8, self.white, "h2"),
            "a3": "", "b3": "", "c3": "", "d3": "", "e3": "", "f3": "", "g3": "", "h3":"",
            "a4": "", "b4": "", "c4": "", "d4": "", "e4": "", "f4": "", "g4": "", "h4":"",
            "a5": "", "b5": "", "c5": "", "d5": "", "e5": "", "f5": "", "g5": "", "h5":"",
            "a6": "", "b6": "", "c6": "", "d6": "", "e6": "", "f6": "", "g6": "", "h6":"",
            "a7": Pawn(1, self.black, "a7"), "b7": Pawn(2, self.black, "b7"), "c7": Pawn(3, self.black, "c7"), "d7": Pawn(4, self.black, "d7"), "e7": Pawn(5,self.black, "e7"), "f7": Pawn(6, self.black, "f7"), "g7": Pawn(7, self.black, "g7"), "h7": Pawn(8, self.black, "h7"),
            "a8": Rook(1, self.black, "h7"), "b8": Knight(1, self.black, "b8"), "c8": Bishop(1, self.black, "c8"), "d8": Queen(1, self.black, "d8"), "e8": King(1, self.black, "e8"), "f8": Bishop(2, self.black, "f8"), "g8": Knight(2, self.black, "g8"), "h8": Rook(2, self.black, "h8"),
        }

        for key in self.board:
            piece = self.board[key]
            if piece != "":
                piece.attach_board(self.board)
    
    def _outcome_of_moving_piece(self, end_output, player_up):
        """
        Remove it from given player class
        """
        if self.board[end_output] == "":
            return
        
        piece = self.board[end_output]
        player_up.lost_a_piece(piece.name)   
        piece.remove()
        return

    def move_piece(self, start, end, piece, player_up):
        self.board[start] = ""
        self._outcome_of_moving_piece(end, player_up)
        self.board[end] = piece
        piece.update_location(end)

    def get_color(self, location):
        piece = self.board[location]
        if piece == "":
            return ""
        
        return piece.color

    def get_board(self):
        return self.board