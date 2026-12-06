from collections import deque
from datetime import datetime
import networkx as nx
from database.dao import DAO


class Model:
    def __init__(self):
        self.stazioni = None
        self.tratte = None
        self.G = nx.Graph()

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        self.stazioni = DAO.get_all_stazioni(year)
        self.tratte = DAO.get_tratte(self.stazioni, year)

        self.G.clear()

        if self.stazioni is not None:
            self.G.add_nodes_from(self.stazioni.values())

        if self.tratte is not None:
            self.G.add_edges_from([(t.s1, t.s2) for t in self.tratte.values()])

    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        return list(self.G.nodes)

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        return len(list(self.G.neighbors(node)))

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        return nx.number_connected_components(self.G)

    def get_reachable(self, start):
        """
        Esegue diverse tecniche di ricerca per ottenere l'elenco di stazioni raggiungibili
        da `start` (escludendo `start` stesso) e restituisce il risultato.
        """
        tic = datetime.now()
        a = self.get_reachable_dfs(start)
        print(f"DFS: {datetime.now() - tic} - {len(a)}")

        tic = datetime.now()
        b = self.get_reachable_bfs(start)
        print(f"BFS: {datetime.now() - tic} - {len(b)}")

        tic = datetime.now()
        c = self.get_reachable_iterative(start)
        print(f"ITER: {datetime.now() - tic} - {len(c)}")

        tic = datetime.now()
        d = self.get_reachable_recursive(start)
        print(f"REC: {datetime.now() - tic} - {len(d)}")

        return a

    def get_reachable_dfs(self, start):
        """Usa networkx.dfs_tree per ottenere i nodi raggiungibili (esclude il nodo iniziale)."""
        tree = nx.dfs_tree(self.G, start)
        nodes = list(tree.nodes)
        if start in nodes:
            nodes.remove(start)
        return nodes

    def get_reachable_bfs(self, start):
        """Usa networkx.bfs_tree per ottenere i nodi raggiungibili (esclude il nodo iniziale)."""
        tree = nx.bfs_tree(self.G, start)
        nodes = list(tree.nodes)
        if start in nodes:
            nodes.remove(start)
        return nodes

    def get_reachable_iterative(self, start):
        """Implementazione iterativa (BFS con deque) che restituisce tutti i nodi raggiungibili."""
        visited = [start]
        to_be_visited = deque(self.G.neighbors(start))

        while to_be_visited:
            temp = to_be_visited.popleft()
            visited.append(temp)

            neighbors = [
                n for n in self.G.neighbors(temp)
                if n not in visited and n not in to_be_visited
            ]
            to_be_visited.extend(neighbors)

        if start in visited:
            visited.remove(start)
        return visited

    def get_reachable_recursive(self, start):
        """Versione ricorsiva (DFS) per ottenere i nodi raggiungibili."""
        visited = []
        self._recursive_visit(start, visited)
        if start in visited:
            visited.remove(start)
        return visited

    def _recursive_visit(self, node, visited):
        visited.append(node)
        for neigh in self.G.neighbors(node):
            if neigh not in visited:
                self._recursive_visit(neigh, visited)