import chess
import chess.pgn
import io

from engine import evaluate_position
from coach import coach_comment


def analyze_pgn(pgn_text):

    game = chess.pgn.read_game(io.StringIO(pgn_text))

    board = game.board()

    analysis = []

    for move in game.mainline_moves():

        board.push(move)

        eval_score = evaluate_position(board)

        advice = coach_comment(eval_score)

        analysis.append(
            f"Move: {move} | Eval: {eval_score} | {advice}"
        )

    return "\n".join(analysis)