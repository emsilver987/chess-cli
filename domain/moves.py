"""
Will specify common moves a user may wish to make
All legal moves will be returned in ["a2", "b2",..., "e2"] fromat
In arr format 8 is out of bounds
"""
import string

def _encode_to_arr(location) -> tuple[int, int]:
    """
    encode to 1-indexed (row, col) tuple
    for a1, expect 1,1
    """

    list(location)
    col, row = location
    
    alphabet_to_index = {char: idx for idx, char in enumerate(string.ascii_lowercase, start=1)}

    return ( int(row) , int(alphabet_to_index[col]) ) 

def _encode_to_output(row, col):
    index_to_char = dict(enumerate(string.ascii_lowercase, start=1))

    return "".join([row, index_to_char[col]])

def _legal_move(row, col, color):
    from domain.board import Board

    board_map = Board.board

    piece = board_map[_encode_to_output(row,col)]

    if piece == "" :
        return True
    
    if piece.color != color:
        return True
    
    return False

def move_forward_one(location, color):
    row, col = _encode_to_arr(location)
    moves = []
    
    if _legal_move(row+1, col, color):
        moves.append(_encode_to_output(row+1, col))
    
    return moves

def move_adjacent_one(location, color):
    row, col = _encode_to_arr(location)
    moves = []

    if row + 1 < 9 and col - 1 > 0 and _legal_move(row+1, col-1, color):
        moves.append(_encode_to_output(row+1, col-1))
    
    if row + 1 < 9 and col + 1 < 9 and _legal_move(row+1, col+1, color):
        moves.append(_encode_to_output(row+1, col+1))
    
    return moves

def move_horizontal(location, color):
    row, col = _encode_to_arr(location)
    moves = []

    for i in range(col-1, -1, 0):
        if not _legal_move(row, i, color):
            break

        moves.append(_encode_to_output(row, i))
    
    # skip current position

    for i in range(col+1, 9):
        if not _legal_move(row, i, color):
            break

        moves.append(_encode_to_output(row, i))
    
    return moves

def move_vertical(location, color):
    row, col = _encode_to_arr(location)
    moves = []

    for i in range(row-1, -1, 0):
        if not _legal_move(i, col, color):
            break

        moves.append(_encode_to_output(i, col))
    
    # skip current position

    for i in range(row+1, 9):
        if not _legal_move(i, col, color):
            break

        moves.append(_encode_to_output(i, col))
    
    return moves

def move_adjacent(location, color):
    row, col = _encode_to_arr(location)
    moves = []

    new_row, new_col = row+1, col+1
    while new_row < 9 and new_col < 9:
        if not _legal_move(new_row, new_col, color):
            break

        moves.append(_encode_to_output(new_row, new_col))
        new_row += 1
        new_col += 1
    
    new_row, new_col = row+1, col-1
    while new_row < 9 and new_col > 0:
        if not _legal_move(new_row, new_col, color):
            break

        moves.append(_encode_to_output(new_row, new_col))
        new_row += 1
        new_col -= 1
    
    new_row, new_col = row-1, col-1
    while new_row > 0 and new_col > 0:
        if not _legal_move(new_row, new_col, color):
            break

        moves.append(_encode_to_output(new_row, new_col))
        new_row -= 1
        new_col -= 1

    new_row, new_col = row-1, col+1
    while new_row > 0 and new_col < 9:
        if not _legal_move(new_row, new_col, color):
            break

        moves.append(_encode_to_output(new_row, new_col))
        new_row -= 1
        new_col += 1
    
    return moves

def move_leap(location, color):
    row, col = _encode_to_arr(location)
    moves = []

    possible_moves = [(1, 2), (2, 1), (-1, 2), (1, -2), (2, -1), (-2, 1), (-1, -2), (-2, -1)]

    for add_row, add_col in possible_moves:
        new_row, new_col = row + add_row, col + add_col

        if new_col > 0 and new_col < 9 and new_row < 9 and new_row > 0 and _legal_move(new_row, new_col, color):
            moves.append(_encode_to_output(new_row, new_col))
        
    return moves

def move_around_one(location, color):
    row, col = _encode_to_arr(location)
    moves = []

    possible_moves = [(1, 0), (1, 1), (0, 1), (-1, 0), (0, -1), (-1, -1), (1, -1), (-1, 1)]

    for add_row, add_col in possible_moves:
        new_row, new_col = row + add_row, col + add_col

        if new_col > 0 and new_col < 9 and new_row < 9 and new_row > 0 and _legal_move(new_row, new_col, color):
            moves.append(_encode_to_output(new_row, new_col))
        
    return moves





