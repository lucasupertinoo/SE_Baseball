import networkx as nx
from database.dao import DAO
from itertools import combinations

class Model:
    def __init__(self):
        self.G = nx.Graph()
        self.anni = DAO.get_years() or [] # Visto che non è filtrato dall'anno lo definisco nella init
        self.id_map = {}    # Ha come chiave l'id e come valore l'oggetto: serve per recuperarli facilmente
        self.squadre_anno = []

    def load_teams(self, year):
        squadre = DAO.get_teams(year)
        self.squadre_anno = sorted(squadre, key=lambda t: t.team_code) if squadre else []
        return self.squadre_anno

    # La lambda funziona come " lambda PARAMETRO : COSA RESTITUISCE poi EVENTUALI CONDIZIONI
    # La lambda lavora con i parametri che sono gli elementi della cosa che gli hai passato come pezzo prima della virgola in sorted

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

        # Preparo i nodi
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

        for t1, t2 in combinations(squadre, 2): # Prende i dati da squadre e crea gruppi di 2
            peso = salary_map.get(t1.id, 0.0) + salary_map.get(t2.id, 0.0)  # Dammi il valore altrimenti usa 0.0
            self.G.add_edge(t1.id, t2.id, weight=peso)


    def count_teams_per_year(self, year):
        squadre = DAO.get_teams(year)
        if squadre is None:
            return None
        return len(squadre)


    def cerca_cammino_minimo(self, K, squadra):

        if squadra not in self.G:
            if str(squadra).isdigit() and int(squadra) in self.G:
                squadra = int(squadra)
            elif str(squadra) in self.G:
                squadra = str(squadra)
            else:
                return [squadra], 0

        if self.G.number_of_edges() == 0:
            return [squadra], 0

        best_path = [squadra]
        best_peso = 0

        def ricorsione(parziale, peso_corrente, ultimo_peso):
            nonlocal best_path, best_peso

            if peso_corrente > best_peso:
                best_peso = peso_corrente
                best_path = list(parziale)

            ultimo = parziale[-1]

            candidati = []
            for vicino in self.G.neighbors(ultimo):
                if vicino in parziale:
                    continue
                peso = self.G[ultimo][vicino].get("weight")
                if peso is None:
                    continue
                if ultimo_peso is not None and peso >= ultimo_peso:
                    continue
                candidati.append((vicino, peso))

            candidati.sort(key=lambda x: x[1], reverse=True)

            for vicino, peso in candidati[:K]:
                parziale.append(vicino)
                ricorsione(parziale, peso_corrente + peso, peso)
                parziale.pop()

        ricorsione([squadra], 0, None)
        return best_path, best_peso
