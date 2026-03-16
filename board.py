import chess
import chess.svg

def create_board_image(fen):

    board = chess.Board(fen)

    svg = chess.svg.board(board=board)

    path = "board.svg"

    with open(path, "w", encoding="utf-8") as f:
        f.write(svg)

    return path