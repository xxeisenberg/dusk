from textual.app import App, ComposeResult
from textual.widgets import Header, Footer, DataTable

DUMMY_ROWS = [
    ("Name", "Size", "Usage"),
    ("wallpapers", "1.4GB", "47.32%"),
    ("Screenshots","824 MiB","32.4%"),
    ("Photos", "261 MiB", "10.3%")
]

class Dusk(App):
    TITLE = "dusk"

    def compose(self) -> ComposeResult:
        yield Header()
        yield DataTable()
        yield Footer()

    def on_mount(self):
        table = self.query_one(DataTable)
        table.add_columns(*DUMMY_ROWS[0])
        table.add_rows(DUMMY_ROWS[1:])
        table.cursor_type = "row"