import random

puzzles = [

("8/8/8/3k4/8/3Q4/3K4/8 w - - 0 1", "Mate in 1"),

("8/8/8/8/4k3/4Q3/4K3/8 w - - 0 1", "Mate in 1"),

]

def random_puzzle():

    return random.choice(puzzles)