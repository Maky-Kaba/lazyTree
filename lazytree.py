#!/home/hybridubuntu/MakyDEvFolder/lazyTree/.venv/bin/python
from textual.app import App, ComposeResult
from textual.widgets import DirectoryTree, Header, Footer

class LazyTreeApp(App):
    """A simple, lazy-loading file explorer app."""

    BINDINGS = [
        ("q", "quit", "Quit"),
    ]

    def compose(self) -> ComposeResult:
        """Create child widgets for the app."""
        yield Header()
        yield DirectoryTree("./")
        yield Footer()

if __name__ == "__main__":
    app = LazyTreeApp()
    app.run()