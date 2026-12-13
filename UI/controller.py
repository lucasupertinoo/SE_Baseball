import flet as ft
from UI.view import View
from model.model import Model

class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def popola_anni(self):
        self._view.dd_anno.options = [ft.dropdown.Option(str(a)) for a in self._model.anni]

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

        #########################################################################

    def handle_percorso(self, e):
        """ Handler per gestire il problema ricorsivo di ricerca del percorso """""
        # TODO

    """ Altri possibili metodi per gestire di dd_anno """""
    # TODO