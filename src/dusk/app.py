from textual.app import App, ComposeResult
from textual.widgets import Header, Footer, DataTable, Static
from . import scanner
import os
import humanize
from rich.progress_bar import ProgressBar


class Dusk(App):
    TITLE = "dusk"

    CSS = """
    #info {
        height: auto;
        padding: 1 2;
    }
    """

    BINDINGS = [
        ("backspace", "go_back", "Back"),
        ("r", "refresh", "Refresh"),
        ("q", "quit", "Quit")
    ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.current_path = os.getcwd()
        self.data = []

    def compose(self) -> ComposeResult:
        yield Header()
        yield Static(id="info")
        yield DataTable()
        yield Footer()

    def on_mount(self):
        table = self.query_one(DataTable)
        table.add_columns("Name", "Size", "Percentage", "Usage")
        table.add_rows(self.data)
        table.cursor_type = "row"
        self.load_dir()

    def load_dir(self):
        self.total_size, self.data = scanner.scan_directory(self.current_path)

        table = self.query_one(DataTable)
        table.clear()

        for res in self.data:
            name = res["name"]
            size = humanize.naturalsize(res["size"])
            percentage = res["percentage"]
            bar = ProgressBar(total=100, completed=percentage, width=20, complete_style="cyan", style="grey23")

            per = f"{bar} {percentage:.2f}%"

            if res["is_dir"]:
                name = f"> {name}"

            if not res.get("accessible", True):
                size += "(Incomplete)"

            table.add_row(name, size, per, bar)

        self.query_one("#info", Static).update(
            f"Path: {self.current_path}\n"
            f"Total: {humanize.naturalsize(self.total_size)}"
        )

    def on_data_table_row_selected(self, event):
        selected = self.data[event.cursor_row]

        if selected["is_dir"]:
            path = os.path.join(self.current_path, selected["name"])

            if os.access(path, os.R_OK | os.X_OK):
                self.current_path = path
                self.load_dir()

            else:
                self.notify("Permission denied", severity="error")

    def action_go_back(self):
        self.current_path = os.path.dirname(self.current_path)
        self.load_dir()

    def action_refresh(self):
        self.load_dir()