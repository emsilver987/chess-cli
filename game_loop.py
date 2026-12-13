from multiprocessing import Value
from types import NoneType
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

def _process_coordinate(user_input):
    """
    Boolean, coordinate (letter_number form)
    ex. True, a4
    """
    letters = set(["a", "b", "c", "d", "e", "f", "g", "h"])
    list(user_input)

    if len(user_input) != 2:
        return (False, None)
    
    try:
        int(user_input[1])
        letter, number = str(user_input[0]), int(user_input[1])

    except ValueError: 
        letter, number = str(user_input[1]), int(user_input[0])

    if letter in letters and 1 <= number and number <= 8:
        return (True, "".join([letter, str(number)]))


def _select_move():
    pass

def _available_moves(board):
    correct = False

    while not correct:
        user_input = input("Enter the coordinates of the piece you are interested in (i.e. a2, b7)\n")
        correct, coordinate = _process_coordinate(user_input)

    if board.board[coordinate] == "":
        print("That is not a piece, try again")
        _available_moves(board)
        return
    
    moves = board.board[coordinate].get_total_legal_moves()
    print("For your", board.board[coordinate].name, "piece at", coordinate, "you can" +
    "make the following the following moves", moves)
    return

def main():
    white = Player("White")
    black = Player("Black")
    _welcome_message(white, black)
    board = Board(white.color, black.color)
    print_board(board)
    option = input("1. Select a move\n2. See available moves for a piece\n")
    if option == "1":
        _select_move()
    elif option == "2":
        _available_moves(board)

if __name__ == "__main__":
    main()