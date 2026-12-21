from textual.app import App, ComposeResult
from textual.widgets import Header, Footer, DataTable
from . import scanner
import os
import humanize


class Dusk(App):
    TITLE = "dusk"

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.current_path = os.getcwd()
        size, data = scanner.scan_directory(self.current_path)
        result = data
        final =[]
        for res in result:
            res["size"] = humanize.naturalsize(res["size"])
            res["percentage"] = f"{res["percentage"]}%"
            if res["is_dir"] == True:
                res["name"] = f"> {res["name"]}"
            del res["is_dir"]
            final.append(tuple([res["name"], res["size"], res["percentage"]]))
        self.data = final

    def compose(self) -> ComposeResult:
        yield Header()
        yield DataTable()
        yield Footer()

    def on_mount(self):
        table = self.query_one(DataTable)
        table.add_columns("Name", "Size", "Percentage")
        table.add_rows(self.data)
        table.cursor_type = "row"