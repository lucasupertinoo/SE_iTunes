import networkx as nx
from database.dao import DAO

class Model:

    def __init__(self):

        self.G = nx.Graph()
        self._best_sol = []
        self._best_score = 0

    def build_graph(self, durata):
        self.G.clear()
        albums = DAO.get_album(durata)
        connections = DAO.get_connections()
        if albums is None or connections is None:
            return
        self.album_id_map = {oggetto.id: oggetto for oggetto in albums}
        # Questo mi costruisce un dizionario: la chiave è l'ID preso da dentro l'oggetto, il valore è tutto l'oggetto
        # compreso di nuovo l'ID
        self.G.add_nodes_from(albums)

        for c in connections:
            a1 = self.album_id_map.get(c.album_id1)
            a2 = self.album_id_map.get(c.album_id2)
            if a1 is not None and a2 is not None and a1 != a2:
                self.G.add_edge(a1, a2)
        return True

    def analizza_componente(self, album):
        componente = nx.node_connected_component(self.G, album)
        durata = sum(a.durata_totale for a in componente)
        return len(componente), durata

    def costruisci_set(self, album, durata):
        componente = nx.node_connected_component(self.G, album)
        durata_corrente = album.durata_totale
        self.best_sol = []
        self.best_score = 0
        if durata_corrente > durata:
            return self.best_sol, self.best_score

        self.ricorsione([album], durata_corrente, componente, durata)
        return self.best_sol, self.best_score

    def ricorsione(self, parziale, durata_corrente, componente, durata):
        if len(parziale) > len(self._best_sol):
            self.best_sol = parziale.copy()
            self.best_score = durata_corrente

        for a in componente:
            if a not in parziale and (len(parziale) == 1 or a.id > parziale[-1].id) and (durata_corrente + a.durata_totale <= durata):
                parziale.append(a)
                self.ricorsione(parziale, durata_corrente + a.durata_totale, componente, durata)
                parziale.pop()








