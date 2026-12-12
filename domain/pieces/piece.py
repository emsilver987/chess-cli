class Piece:
    
    def __init__(self, piece_num, color, location):
        self.piece_num = piece_num
        self.color = color
        self.location = location
    
    def get_piece(self):
        return (self.piece_num, self.color, self.location)