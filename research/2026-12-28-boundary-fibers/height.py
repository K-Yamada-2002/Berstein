"""Global Perron cap for the three-word shift, with no exceptional center."""
from bounds import T
from roots import background, cap, greedy, BASE


def background_edges():
    graph = {i:[] for i in range(-T.n,T.n)}
    for i,row in enumerate(T.edges):
        for d,j in enumerate(row,1):
            if j >= 0:
                graph[i].append((d,j))
                graph[~j].append((d,~i))
    assert all(graph.values())
    costs = []
    for i,(_,_,j) in enumerate(T.edges):
        if j>=0:
            costs.append(cap(greedy(graph,~i),greedy(graph,j)))
    assert max(costs)<BASE and min(costs)==0
    print(background(),len(costs),costs.count(0))


if __name__ == "__main__":
    background_edges()
