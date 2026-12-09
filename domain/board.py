from pieces.pawn import Pawn

class Board:

    def __init__(self, white, black):
        self.white = white
        self.black = black
        self.board = {}
    
    # ex: class is rook. method piece assigns a (piece number and player)
    def fresh_board(self):
        self.board = {
            "a1": rook.piece(1, self.white), "b1": knight.piece(1, self.white), "c1": bishop.piece(1, self.white), "d1": queen.piece(1, self.white), "e1": king.piece(1, self.white), "f1": bishop.piece(2, self.white), "g1": knight.piece(2, self.white), "h1": rook.piece(2, self.white),
            "a2": Pawn(1, self.white, "a2"), "b2": Pawn(2, self.white, "b2"), "c2": Pawn(3, self.white, "c2"), "d2": Pawn(4, self.white, "d2"), "e2": Pawn(5,self.white, "e2"), "f2": Pawn(6, self.white, "f2"), "g2": Pawn(7, self.white, "g2"), "h2": Pawn(8, self.white, "h2"),
            "a3": "", "b3": "", "c3": "", "d3": "", "e3": "", "f3": "", "g3": "", "h3":"",
            "a4": "", "b4": "", "c4": "", "d4": "", "e4": "", "f4": "", "g4": "", "h4":"",
            "a5": "", "b5": "", "c5": "", "d5": "", "e5": "", "f5": "", "g5": "", "h5":"",
            "a6": "", "b6": "", "c6": "", "d6": "", "e6": "", "f6": "", "g6": "", "h6":"",
            "a7": Pawn(1, self.black, "a7"), "b7": Pawn(2, self.black, "b7"), "c7": Pawn(3, self.black, "c7"), "d7": Pawn(4, self.black, "d7"), "e7": Pawn(5,self.black, "e7"), "f7": Pawn(6, self.black, "f7"), "g7": Pawn(7, self.black, "g7"), "h7": Pawn(8, self.black, "h7"),
            "a8": rook.piece(1, self.black, h7), "b8": knight.piece(1, self.black), "c8": bishop.piece(1, self.black), "d1": queen.piece(1, self.black), "e1": king.piece(1, self.black), "f1": bishop.piece(2, self.black), "g1": knight.piece(2, self.black), "h1": rook.piece(2, self.black),
        }
    
    def get_board(self):
        return self.board