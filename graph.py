import matplotlib.pyplot as plt

def create_graph(evals):

    plt.plot(evals)

    plt.title("Evaluation")

    path = "graph.png"

    plt.savefig(path)

    plt.close()

    return path