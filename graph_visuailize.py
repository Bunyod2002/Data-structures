class Graph_1:
    """Граф на основе матрицы смежности."""

    def __init__(self, vertices, directed=False):
        self.vertices = list(vertices)
        self.index = {vertex: i for i, vertex in enumerate(self.vertices)}
        self.directed = directed
        n = len(self.vertices)
        self.matrix = [[0] * n for _ in range(n)]

    def _check_vertex(self, vertex):
        if vertex not in self.index:
            raise ValueError(f"Неизвестная вершина: {vertex}")

    def add_edge(self, u, v, weight=1):
        """Добавление ребра (для ориентированного графа — дуги u -> v)."""
        if weight == 0:
            raise ValueError("Вес ребра не должен быть равен 0 (0 означает отсутствие ребра)")
        self._check_vertex(u)
        self._check_vertex(v)
        i = self.index[u]
        j = self.index[v]
        self.matrix[i][j] = weight
        if not self.directed:
            self.matrix[j][i] = weight

    def has_edge(self, u, v):
        """Проверка наличия ребра u -> v."""
        self._check_vertex(u)
        self._check_vertex(v)
        i = self.index[u]
        j = self.index[v]
        return self.matrix[i][j] != 0

    def neighbours(self, u):
        """Возвращает список пар [сосед, вес_ребра] для вершины u."""
        self._check_vertex(u)
        i = self.index[u]
        res = []
        for idx, weight in enumerate(self.matrix[i]):
            if weight != 0:
                res.append([self.vertices[idx], weight])
        return res
        
class Graph_2:
    """Список смежностей для взвешенного графа."""

    def __init__(self, vertices, directed=False):
        self.adj = {vertex: {} for vertex in vertices}
        self.directed = directed

    def _check_vertex(self, vertex):
        if vertex not in self.adj:
            raise ValueError(f"Неизвестная вершина: {vertex}")

    def add_edge(self, u, v, weight=1):
        self._check_vertex(u)
        self._check_vertex(v)
        self.adj[u][v] = weight
        if not self.directed:
            self.adj[v][u] = weight

    def has_edge(self, u, v):
        self._check_vertex(u)
        self._check_vertex(v)
        return v in self.adj[u]

    def neighbours(self, u):
        self._check_vertex(u)
        edges = self.adj[u]
        return [(edge, edges[edge]) for edge in edges]
    

class Graph_3:
    """Список ребер"""

    def __init__(self, vertices, directed=False):
        self.vertices = list(vertices)
        if len(set(self.vertices)) != len(self.vertices):
            raise ValueError("Вершины не должны повторяться")
        self.vertex_set = set(self.vertices)
        self.edges = []
        self.directed = directed

    def _check_vertex(self, vertex):
        if vertex not in self.vertex_set:
            raise ValueError(f"Неизвестная вершина: {vertex}")

    def add_edge(self, u, v, weight=1):
        self._check_vertex(u)
        self._check_vertex(v)
        self.edges.append([u, v, weight])
        if not self.directed:
            self.edges.append([v, u, weight])

    def has_edge(self, u, v):
        self._check_vertex(u)
        self._check_vertex(v)
        for edge in self.edges:
            if edge[0] == u and edge[1] == v:
                return True
        return False

    def neighbours(self, u):
        self._check_vertex(u)
        res = []
        for edge in self.edges:
            if edge[0] == u:
                res.append((edge[1], edge[2]))
        return res
    
    
