import flet as ft
from UI.view import View
from model.model import Model

class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model
        self._selected_album = None

    def handle_crea_grafo(self, e):
        """ Handler per gestire creazione del grafo """""

        durata = self._view.txt_durata.value

        if durata is None or durata.strip() == "":
            self._view.show_alert("Inserisci una durata")
            return
        try:
            value = float(durata)
        except ValueError:
            self._view.show_alert("Inserisci una durata valida")
            return

        if not self._model.build_graph(value):  # Basta chiamarlo qua il build graph
            self._view.show_alert("Errore di accesso al database")
            return
        self._view.lista_visualizzazione_1.controls.clear()

        self._view.lista_visualizzazione_1.controls.append(ft.Text(f" Numero di nodi: {self._model.G.number_of_nodes()}"))
        self._view.lista_visualizzazione_1.controls.append(
            ft.Text(f" Numero di collegamenti: {self._model.G.number_of_edges()}"))
        # Number of nodes e Number of edges sono dentro networkx

        self._view.dd_album.options = []
        for a in self._model.G.nodes:  # Anche .nodes è di networkx
            self._view.dd_album.options.append(ft.dropdown.Option(key=str(a.id), text=a.title))

        self._view.dd_album.value = None
        self._selected_album = None
        # Azzero il valore preso dalla view per l'album

        self._view.update()

    def get_selected_album(self, e):
        """ Handler per gestire la selezione dell'album dal dropdown """""
        album_id = self._view.dd_album.value
        if album_id is None:
            self._selected_album = None
            self._view.show_alert(f"Selezionare un album")
            return
        self._selected_album = self._model.album_id_map.get(int(album_id))

        # Con la mappa di sopra prendiamo tutto l'oggetto album

    def handle_analisi_comp(self, e):
        """ Handler per gestire l'analisi della componente connessa """""
        if self._selected_album is None:
            self._view.show_alert(f"Selezionare un album")
            return  # Sempre il return dopo l'alert

        dimensione, durata = self._model.analizza_componente(self._selected_album)

        self._view.lista_visualizzazione_2.controls.clear()
        self._view.lista_visualizzazione_2.controls.append(ft.Text(f"Dimensione componente: {dimensione}"))
        self._view.lista_visualizzazione_2.controls.append(ft.Text(f"Durata totale: {durata:.2f} minuti"))
        self._view.update()


    def handle_get_set_album(self, e):
        """ Handler per gestire il problema ricorsivo di ricerca del set di album """""
        if self._selected_album is None:
            self._view.show_alert("Selezionare un album")
            return
        try:
            durata = float(self._view.txt_durata_totale.value)
        except ValueError:
            self._view.show_alert("Inserisci una durata valida")
            return

        set, dur = self._model.costruisci_set(self._selected_album, durata)

        self._view.lista_visualizzazione_3.controls.clear()
        self._view.lista_visualizzazione_3.controls.append(ft.Text(f"Set trovato: {len(set)} album, {dur} minuti"))
        for elemento in set:
            self._view.lista_visualizzazione_3.controls.append(ft.Text(str(elemento)))
        self._view.update()
