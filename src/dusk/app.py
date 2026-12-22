from textual.app import App, ComposeResult
from textual.widgets import Header, Footer, DataTable, Static
from . import scanner
import os
import humanize
from rich.progress_bar import ProgressBar
from textual import work


class Dusk(App):
    TITLE = "dusk"

    CSS = """
    Screen {
        overflow: hidden;
    }

    #info {
        height: auto;
        padding: 1 2;
    }

    DataTable {
        height: 1fr;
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
        table.cursor_type = "row"
        self.load_dir()

    def render_dir(self):
        table = self.query_one(DataTable)
        table.clear()

        for res in self.data:
            name = res["name"]
            size = humanize.naturalsize(res["size"])
            percentage = res["percentage"]
            bar = ProgressBar(total=100, completed=percentage, width=20, complete_style="cyan", style="grey23")

            per = f"{percentage:.2f}%"

            if res["is_dir"]:
                name = f"> {name}"

            if not res.get("accessible", True):
                size += "(Incomplete)"

            table.add_row(name, size, per, bar)

        self.query_one("#info", Static).update(
            f"Path: {self.current_path}\n"
            f"Total: {humanize.naturalsize(self.total_size)}"
        )

    @work(thread=True, exclusive=True)
    def load_dir(self):
        path = self.current_path

        self.call_from_thread(self.query_one("#info", Static).update, f"Scanning: {path}...")

        total, data = scanner.scan_directory(path)

        self.call_from_thread(self.finish_scan, path, total, data)

    def finish_scan(self, path, total, data):
        if path != self.current_path:
            return

        self.total_size = total
        self.data = data
        self.render_dir()

    def on_data_table_row_selected(self, event):
        if any(worker.is_running for worker in self.workers):
            return

        selected = self.data[event.cursor_row]

        if selected["is_dir"]:
            path = os.path.join(self.current_path, selected["name"])

            if os.access(path, os.R_OK | os.X_OK):
                self.current_path = path
                self.load_dir()

            else:
                self.notify("Permission denied", severity="error")

    def action_go_back(self):
        if any(worker.is_running for worker in self.workers):
            pass

        self.current_path = os.path.dirname(self.current_path)
        self.load_dir()

    def action_refresh(self):
        if any(worker.is_running for worker in self.workers):
            pass

        self.load_dir()