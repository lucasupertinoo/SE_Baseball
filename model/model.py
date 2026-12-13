import networkx as nx
from database.dao import DAO
from itertools import combinations

class Model:
    def __init__(self):
        self.G = nx.Graph()
        self.anni = DAO.get_years() or [] # Visto che non è filtrato dall'anno lo definisco nella init
        self.id_map = {}
        self.squadre_anno = []

    def load_teams(self, year):
        squadre = DAO.get_teams(year)
        self.squadre_anno = sorted(squadre, key=lambda t: t.team_code) if squadre else []
        return self.squadre_anno

    def get_neighbors_sorted(self, team_id):
        if team_id not in self.G:
            return []
        vicini = [(self.id_map[v], self.G[team_id][v]["weight"]) for v in self.G.neighbors(team_id)]
        return sorted(vicini, key=lambda x: x[1], reverse=True)

    def build_weighted_graph(self, year: int):

        squadre = DAO.get_teams(year)
        salari = DAO.get_salaries(year)
        self.G.clear()  # Prima cosa pulisco il grafo

        if squadre is None or salari is None:
            return

        self.id_map = {m.id: m for m in squadre}
        for squadra in self.id_map:
            if squadra not in self.G:
                self.G.add_node(squadra)

        # Uso questo ciclo quando voglio due cose successive senza vincoli sulle coppie
        salary_map = {
            s.team_id: float(s.totale)
            for s in salari
            if s.totale is not None
        }

        for t1, t2 in combinations(squadre, 2):
            peso = salary_map.get(t1.id, 0.0) + salary_map.get(t2.id, 0.0)
            self.G.add_edge(t1.id, t2.id, weight=peso)


    def count_teams_per_year(self, year):
        squadre = DAO.get_teams(year)
        if squadre is None:
            return None
        return len(squadre)

    ##########################################################


    def cerca_cammino_minimo(self, soglia):
        # Nel model facciamo la ricerca ricorsiva: bene mettere un metodo e dentro questo metodo metterne un altro che fa la ricorsione

        # Facciamo subito i controlli e inizializziamo le strutture utili
        if self.G.number_of_edges() == 0:
            return []

        best_path = []
        best_peso = float("inf")    # Modo per dire numero infinito

        def ricorsione(parziale, peso_corrente):
            nonlocal best_path, best_peso   # Sono esterni

            if peso_corrente >= best_peso:
                return
            # Se gli do un gruppo di archi che pesa di più lo tolgo subito dato che non può più essere il minimo

            # Se salto qua sotto, di sicuro ho un peso minore del minimo attuale

            ultimo = parziale[-1]
            # Almeno 3 nodi => almeno 2 archi
            if len(parziale) >= 3: # Guardo se sono arrivato in fondo e guardo i vincoli
                best_peso = peso_corrente
                best_path = list(parziale)  # copia indipendente
                return

            for vicino in self.G.neighbors(ultimo):
                if vicino in parziale:
                    continue    # Parziale contiene già tutti i nodi esplorati: se il vicino è già lì allora non lo conto più
                peso_arco = self.G[ultimo][vicino].get("peso")
                if peso_arco is not None and peso_arco > soglia:    # Controllo che superi la soglia
                    parziale.append(vicino) # Lo visito
                    ricorsione(parziale, peso_corrente + peso_arco)     # Ricorro
                    parziale.pop()  # Backtracking

        for nodo in self.G.nodes():
            ricorsione([nodo], 0)
        return best_path
