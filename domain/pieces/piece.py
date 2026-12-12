class Piece:
    
    def __init__(self, piece_num, color, location):
        self.piece_num = piece_num
        self.color = color
        self.location = location
    
    def get_number_color_location(self):
        return (self.piece_num, self.color, self.location)
    
    def get_piece_name(self):
        return self.name
    