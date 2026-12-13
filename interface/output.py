"""
Initial output just in text form in CLI
Not meant to look great yet
"""
from domain.moves import _encode_to_arr
from domain.board import Board
from domain.pieces.piece import Piece

def _transform_ordering_into_output(row_col_arr, pos_to_piece):
    """
    Returns an in-order array of pieces that can be printed out
    """
    
    for i in range(len(row_col_arr)):
        piece = pos_to_piece[row_col_arr[i]]

        if piece == "":
            row_col_arr[i] = "."
            continue

        name = piece.name

        match name:
            case "Rook":
                output = "r"
            case "Queen":
                output = "q"
            case "King":
                output = "k"
            case "Knight":
                output = "n"
            case "Pawn":
                output = "p"
            case "Bishop":
                output = "b"
        
        if piece.get_color() == "White":
            output = output.upper()

        row_col_arr[i] = output
    
    return row_col_arr


def _get_ordering(board):
    """
    return:
    ordered list of ouput, hashmap connecting ordering to a piece
    """
    board_map = board.get_board()

    row_col_arr = []
    pos_to_piece= {}

    for coord, piece in board_map.items():
        row, col = _encode_to_arr(coord)
        order_to_output = int(col) + (int(row) * 10) # this lets all the difference in cols go before the rows to perserve ordering
        row_col_arr.append(order_to_output)

        if piece == "":
            pos_to_piece[order_to_output] = ""
        else:
            pos_to_piece[order_to_output] = piece
    
    row_col_arr.sort()
    
    return row_col_arr, pos_to_piece


def print_board(board):
    """
    basic cli implementation
    """
    row_col_arr, pos_to_piece = _get_ordering(board)
    ordering_arr = _transform_ordering_into_output(row_col_arr, pos_to_piece)[::-1]
    print("      ","      ".join(["a","b","c","d","e","f","g","h"]))
    print("     ______________________________________________________")

    for i in range(0, len(ordering_arr), 8):
        print(8-i//8,"   |","      ".join(ordering_arr[i:i+8][::-1]), "|   ")
        
        if i == 0:
            print("     |                                                    |    BLACK")
        elif i == 48:
            print("     |                                                    |    WHITE")
        elif i == 56:
            print("     |____________________________________________________|")
        else:
            print("     |                                                    |")


def error_message(string):
    print("\n----------------------")
    print("ERROR:", string)
    print("----------------------\n")

def whitespace(num):
    for _ in range(num):
        print("\n")


