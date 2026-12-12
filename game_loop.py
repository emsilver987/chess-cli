from players import Player
from domain import Board

def _setup_game():
    white = Player("white")
    black = Player("black")
    board = Board(white, black)
    return white, black, board.get_board()

def main():
    white, black, board = _setup_game()



if __name__ == "__main__":
    main()