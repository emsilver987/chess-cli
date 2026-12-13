"""
Either need to delete this class or make it useful
"""
from domain.moves import _encode_to_arr

class Piece:
    
    def __init__(self, piece_num, color, location):
        self.piece_num = piece_num
        self.color = color
        self.location = location
        self.board = None

    def get_number_color_location(self):
        return (self.piece_num, self.color.color, self.location)
    
    def get_color(self):
        """
        first .color is player object
        second is on the player object that gets str for color
        """
        return self.color.color
    
    def update_location(self, location):
        self.location = location
        self.location_arr = _encode_to_arr(location)
    
    def attach_board(self, board):
        self.board = board