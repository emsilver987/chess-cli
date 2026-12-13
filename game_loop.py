from multiprocessing import Value
from string import whitespace
from types import NoneType
from players import player
from players.player import Player
from domain.board import Board
from interface.output import print_board
from interface.output import error_message
from interface.output import whitespace

import random

def _state_player(player_object):
    print("You are now Player", player_object.player_number, "playing as", player_object.color)

def _welcome_message(white, black):
    print("______________________")
    print("WELCOME: to chess CLI")
    if random.randint(1,50) < 25:
        print("Player 1 is White")
        white.set_player_number(1)
        black.set_player_number(2)
    else:
        print("Player 1 is Black")
        black.set_player_number(1)
        white.set_player_number(2)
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

def _switch_player_up(white, black, current):

    if white == current:
        return black
    else:
        return white

def pick_move(board, player_up):
    correct = False

    # Pick start coord
    while not correct:
        _state_player(player_up)
        user_input = input("Enter the coordinates of the piece you are interested in (i.e. a2, b7)\n")
        correct, coordinate = _process_coordinate(user_input)

        if board.board[coordinate] == "":
            string = (coordinate, "is not a valid piece, try again")
            error_message(string)
            correct = False
            continue
    
        other_color = board.board[coordinate].get_color()
        if other_color != player_up.color:
            string = (f"Not a valid move. You are {player_up.color} you may not move a {other_color} piece. Try again.")
            error_message(string)
            correct = False
    
    # print available moves
    moves = board.board[coordinate].get_total_legal_moves()
    whitespace(8)
    print_board(board)
    print(f"Player {player_up.player_number} has a {board.board[coordinate].name} piece at {coordinate} you can make the following the following moves:")
    for move in moves:
        print(board.board[coordinate].name, coordinate, "--->", move)
    whitespace(1)

    # pick end coord
    correct = False
    move_set = set(moves)
    while not correct:
        user_input = input("Pick the coordinate you want to move to\n")
        correct, selected_move = _process_coordinate(user_input)
        if selected_move not in move_set:
            print("Not a valid move, try again")
            correct = False
    
    # output
    whitespace(8)
    print(f"Player {player_up.player_number} moved {board.board[coordinate].name} from {coordinate} ---> {selected_move}")
    return (coordinate, selected_move, board.board[coordinate])

def main():
    white = Player("White")
    black = Player("Black")
    _welcome_message(white, black)
    board = Board(white, black)

    if white.player_number == 1:
        player_up = white
    else:
        player_up = black

    while True:
        print_board(board)
        start, end, piece = pick_move(board, player_up)
        board.move_piece(start, end, piece, player_up)
        player_up = _switch_player_up(white, black, player_up)

if __name__ == "__main__":
    main()