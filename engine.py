import chess
import chess.engine

ENGINE_PATH = "stockfish.exe"

engine = chess.engine.SimpleEngine.popen_uci(ENGINE_PATH)

def evaluate_position(board):

    info = engine.analyse(board, chess.engine.Limit(depth=12))

    score = info["score"].white().score()

    return score