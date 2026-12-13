from domain.pieces import *

class Player:

    def __init__(self, color, score=0):
        self.color = color
        self.lost_pieces = []
        self.player_number = 0

        self.score = score
    
    def lost_a_piece(self, name):
        self.lost_pieces.append(name)
        print("Player", self.player_number, "lost a", name)
    
    def set_player_number(self, num):
        self.player_number = num

    def get_color(self):
        return self.color.get_color()
    