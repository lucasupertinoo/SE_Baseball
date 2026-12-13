import flet as ft

from model.model import Model
from UI.view import View
from UI.controller import Controller


def main(page: ft.Page):
    my_model = Model()
    my_view = View(page)
    my_controller = Controller(my_view, my_model)
    my_view.set_controller(my_controller)
    my_view.load_interface()


ft.app(target=main)


# Scorciatoie
"""
Ctrl + click su un nome (o Ctrl+B): salta alla definizione. Per esempio, da self._model.load_teams arrivi direttamente al metodo nel model.
Ctrl+Alt+←: torna indietro al punto da cui eri partito. Insieme a quella di prima è la coppia più utile: entri nel metodo, lo controlli e torni indietro.
Alt+F7: mostra dove viene usato un metodo. Se handle_anno non viene usato da nessuna parte, non è collegato a niente.
Ctrl+E: elenco dei file aperti di recente, per saltare tra i quattro file senza cercarli.
Ctrl+F12: elenco dei metodi del file aperto, per vedere al volo cosa c'è già nel controller.
Split editor (tasto destro sulla linguetta del file → Split Right): controller a sinistra e model a destra, così vedi entrambi i lati del filo insieme.
"""
