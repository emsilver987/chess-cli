from players.player import Player
from domain.board import Board
from interface.output import print_board

def _setup_game():
    white = Player("white")
    black = Player("black")
    board = Board(white, black)
    print_board(board)
    return white, black, board.get_board()

def main():
    white, black, board = _setup_game()

if __name__ == "__main__":
    main()