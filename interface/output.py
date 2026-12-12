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
        name = piece.get_piece_name()
        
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
            case "":
                output = "."
        
        _, color, _ = piece.get_number_color_location()
        if color.get_color() == "White" and output != ".":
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
        order_to_output = col + (row * 10) # this lets all the difference in cols go before the rows to perserve ordering
        row_col_arr.append(order_to_output)

        if piece == "":
            pos_to_piece[order_to_output] = ""
        else:
            pos_to_piece[order_to_output] = piece.get_piece_name()
    
    row_col_arr.sort()
    
    return row_col_arr, pos_to_piece


def print_board(board):
    row_col_arr, pos_to_piece = _get_ordering(board)
    ordering_arr = _transform_ordering_into_output(row_col_arr, pos_to_piece)

    for i in range(len(ordering_arr)):
        if i % 8 == 0:
            print("\n")
        
        print(ordering_arr + " ")

