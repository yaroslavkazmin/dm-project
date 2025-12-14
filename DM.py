#робить тільки орієнтовані графи, працює очевидно тільки з суміжністю
#я робив проект одним, тому трохи використовував допомогу ші
import random
class graph:
    def __init__(self, n):
        self.n = n
        self.matrix = [[0] * n for i in range(n)]
        for i in range(n):
            self.matrix[i][i] = 1
    def add_edge(self, u, v):
        if u == v:
            return
        self.matrix[u][v] = 1
        self.matrix[v][u] = 1
    def graph_gen(n, density):
        g = graph(n)
        max_edges = n * (n - 1) // 2
        target = int(max_edges * density)
        edges = set()
        while len(edges) < target:
            u = random.randrange(n)
            v = random.randrange(n)
            if u != v:
                edges.add((u,v)
                if u < v
                else (v,u))
        for u,v in edges:
            g.add_edge(u,v)
        return g
    def warshal(self):
        r = [row[:] for row in self.matrix]
        for k in range(self.n):
            for i in range(self.n):
                if r[i][k]:
                    for j in range(self.n):
                        r[i][j] = r[i][j] or (r[i][k] and r[k][j])
        return r
def print_matrix(m):
    for row in m:
        print(*row)

n = int(input("вершини: "))
density = float(input("щільність (від 0 до 1): "))
g = graph.graph_gen(n, density)
print("\nматриця суміжності")
print_matrix(g.matrix)
print("\nматриця досяжності")
print_matrix(g.warshal())

