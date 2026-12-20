import flet as ft
from UI.view import View
from model.model import Model

class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def popola_anni(self):
        self._view.dd_anno.options = [ft.dropdown.Option(str(a)) for a in self._model.anni]

    # Ogni funzione di handle prima ha i controlli e poi ha l'azione.
    # Il controller si occupa solo dei controlli e di far comunicare model e view: non è che si mette a costruire lui
    # il grafo con tutta la logica: lui chiama la funzione del model che lo costruisce e poi aggiorna la view

    def handle_crea_grafo(self, e):
        try:
            anno = int(self._view.dd_anno.value)
        except (TypeError, ValueError):
            self._view.show_alert("Seleziona prima un anno.")
            return
        if anno not in self._model.anni:
            self._view.show_alert("Anno fuori intervallo.")
            return

        self._model.build_weighted_graph(anno)
        self._view.txt_risultato.controls.clear()
        self._view.txt_risultato.controls.append(ft.Text(
            f"Grafo creato: {self._model.G.number_of_nodes()} nodi, {self._model.G.number_of_edges()} archi"))
        self._view.update()

    def handle_dettagli(self, e):
        """ Handler per gestire i dettagli """""
        if self._model.G.number_of_nodes() == 0:
            self._view.show_alert("Crea prima il grafo.")
            return
        if self._view.dd_squadra.value is None:
            self._view.show_alert("Seleziona una squadra.")
            return
        team_id = int(self._view.dd_squadra.value)
        self._view.txt_risultato.controls.clear()
        for t, peso in self._model.get_neighbors_sorted(team_id):
            self._view.txt_risultato.controls.append(ft.Text(f"{t.team_code} ({t.name}) - peso {peso}"))
        self._view.update()

    def handle_anno(self, e):
        try:
            anno = int(self._view.dd_anno.value)
        except (TypeError, ValueError):
            self._view.show_alert("Seleziona un anno.")
            return

        squadre = self._model.load_teams(anno)
        self._model.G.clear()  # il grafo dell'anno precedente non vale più
        self._view.dd_squadra.value = None

        self._view.txt_out_squadre.controls.clear()
        self._view.txt_out_squadre.controls.append(ft.Text(f"Numero squadre: {len(squadre)}"))
        for t in squadre:
            self._view.txt_out_squadre.controls.append(ft.Text(f"{t.team_code} ({t.name})"))

        self._view.dd_squadra.options = [
            ft.dropdown.Option(key=str(t.id), text=f"{t.team_code} - {t.name}") for t in squadre
        ]
        self._view.dd_squadra.value = None
        self._view.txt_risultato.controls.clear()
        self._view.update()

    def handle_percorso(self, e):
        """Handler per gestire il problema ricorsivo di ricerca del percorso."""

        self._view.txt_risultato.controls.clear()

        if self._model.G.number_of_nodes() == 0:
            self._view.show_alert("Crea prima il grafo")
            return

        K = 3  # Setto la variabile K come dice il Readme
        squadra = int(self._view.dd_squadra.value)

        if not squadra:
            self._view.txt_risultato.controls.append(ft.Text("Seleziona prima una squadra."))
            self._view.update()
            return

        if squadra not in self._model.G and str(squadra) not in self._model.G:
            self._view.txt_risultato.controls.append(
                ft.Text(f"La squadra '{squadra}' non è presente nel grafo corrente.")
            )
            self._view.update()
            return

        try:
            percorso, peso_totale = self._model.cerca_cammino_minimo(K, squadra)
        except Exception as e:
            self._view.txt_risultato.controls.append(ft.Text(f"Errore nel calcolo del percorso: {e}"))
            self._view.update()
            return

        if len(percorso) == 0:
            self._view.txt_risultato.controls.append(
                ft.Text("Nessun cammino valido!"))
        else:
            self._view.txt_risultato.controls.append(ft.Text("Cammino massimo:"))
            for i in range(len(percorso) - 1):
                u, v = percorso[i], percorso[i + 1]
                peso = self._model.G[u][v]["weight"]
                m1 = self._model.id_map[u]
                m2 = self._model.id_map[v]
                self._view.txt_risultato.controls.append(
                    ft.Text(f"{m1} --> {m2} [peso: {peso:.2f}]"))
            self._view.txt_risultato.controls.append(ft.Text(f"Peso totale: {peso_totale:.2f}"))

        self._view.update()
