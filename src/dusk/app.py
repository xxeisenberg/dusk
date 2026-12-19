from textual.app import App, ComposeResult
from textual.widgets import Header, Footer, DataTable

class Dusk(App):
    TITLE = "dusk"

    def compose(self) -> ComposeResult:
        yield Header()
        yield DataTable()
        yield Footer()