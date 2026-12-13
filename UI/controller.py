import flet as ft
from UI.view import View
from model.model import Model

class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def handle_crea_grafo(self, e):
        """ Handler per gestire creazione del grafo """""
        try:
            anno = int(self._view.dd_anno.value)
        except ValueError:
            self._view.show_alert("Inserisci un numero valido per l'anno.")
            return
        if anno not in self._model.anni:
            self._view.show_alert("Anno fuori intervallo.")
            return

        self._model.build_weighted_graph(anno)
        self._view.dd_squadra.controls.clear()
        squadre = self._model.get_teams()

        if not squadre:
            self._view.dd_squadra.options = []
            self._view.dd_squadra.value = None
            self._view.page.update()
            return

        self._view.dd_squadra.options = [
            ft.dropdown.Option(key=str(t.id), text=f"{t.team_code} - {t.name}")
            for t in squadre
        ]
        self._view.dd_squadra.value = None
        self._view.page.update()

    def handle_dettagli(self, e):
        """ Handler per gestire i dettagli """""
        # TODO

    def handle_percorso(self, e):
        """ Handler per gestire il problema ricorsivo di ricerca del percorso """""
        # TODO

    """ Altri possibili metodi per gestire di dd_anno """""
    # TODO