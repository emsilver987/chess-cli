from players.player import Player
from domain.board import Board
from interface.output import print_board

import random

def _welcome_message(white, black):
    print("______________________")
    print("WELCOME: to chess CLI")
    if random.randint(1,50) < 25:
        print("Player 1 is White")
        white.player_num = 1
        black.player_num = 2
    else:
        print("Player 1 is Black")
        black.player_num = 1
        white.player_num = 2
    print("----------------------")

def main():
    white = Player("White")
    black = Player("Black")
    _welcome_message(white, black)
    board = Board(white.color, black.color)
    print_board(board)
    print("1. Select a move")
    print("2. See available moves for a piece")

if __name__ == "__main__":
    main()