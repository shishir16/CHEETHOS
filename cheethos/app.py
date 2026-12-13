"""CHEETHOS — Cheetah + Ethos: Textual TUI for programming syntax quick references."""

from __future__ import annotations

from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.containers import Horizontal, Vertical, VerticalScroll
from textual.screen import ModalScreen
from textual.widgets import (
    Button,
    Footer,
    Header,
    Label,
    ListItem,
    ListView,
    Markdown,
    OptionList,
    Static,
)
from textual.widgets.option_list import Option

from cheethos.data import get_categories, get_reference, get_snippets
from cheethos.settings import SUPPORTED_LANGUAGES, load_settings, save_settings


class CategoryItem(ListItem):
    def __init__(self, category: str) -> None:
        super().__init__(Label(category))
        self.category = category


class SnippetCard(Static):
    """One syntax snippet with title and code block."""

    def __init__(self, title: str, code: str) -> None:
        super().__init__()
        self._title = title
        self._code = code

    def compose(self) -> ComposeResult:
        yield Static(self._title, classes="snippet-title")
        yield Markdown(f"```\n{self._code}\n```", classes="snippet-code")


class SettingsScreen(ModalScreen[str | None]):
    """Choose the active programming language."""

    BINDINGS = [
        Binding("escape", "cancel", "Cancel", show=True),
    ]

    def __init__(self, current: str) -> None:
        super().__init__()
        self.current = current

    def compose(self) -> ComposeResult:
        with Vertical(id="settings-dialog"):
            yield Label("Settings", id="settings-title")
            yield Label("Programming language", classes="settings-hint")
            options = [
                Option(
                    f"{'● ' if key == self.current else '  '}{label}",
                    id=key,
                )
                for key, label in SUPPORTED_LANGUAGES.items()
            ]
            option_list = OptionList(*options, id="language-options")
            yield option_list
            with Horizontal(id="settings-actions"):
                yield Button("Save", variant="primary", id="save")
                yield Button("Cancel", variant="default", id="cancel")

    def on_mount(self) -> None:
        option_list = self.query_one("#language-options", OptionList)
        keys = list(SUPPORTED_LANGUAGES.keys())
        if self.current in keys:
            option_list.highlighted = keys.index(self.current)

    def _selected_language(self) -> str | None:
        option_list = self.query_one("#language-options", OptionList)
        highlighted = option_list.highlighted
        if highlighted is None:
            return None
        option = option_list.get_option_at_index(highlighted)
        return str(option.id) if option.id is not None else None

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "save":
            self.dismiss(self._selected_language())
        else:
            self.dismiss(None)

    def on_option_list_option_selected(
        self, event: OptionList.OptionSelected
    ) -> None:
        if event.option.id is not None:
            self.dismiss(str(event.option.id))

    def action_cancel(self) -> None:
        self.dismiss(None)


class CheethosApp(App[None]):
    """Quick syntax reference TUI for programmers."""

    TITLE = "CHEETHOS"
    SUB_TITLE = "Cheetah + Ethos · syntax quick reference"

    CSS = """
    Screen {
        background: #0f1419;
    }

    Header {
        background: #1a2332;
        color: #e7ecf3;
        text-style: bold;
    }

    Footer {
        background: #1a2332;
    }

    #body {
        height: 1fr;
    }

    #sidebar {
        width: 28;
        background: #151c27;
        border-right: tall #2a3544;
        padding: 1 0;
    }

    #sidebar-title {
        color: #7dd3fc;
        text-style: bold;
        padding: 0 2 1 2;
    }

    #language-badge {
        color: #94a3b8;
        padding: 0 2 1 2;
    }

    #category-list {
        height: 1fr;
        background: transparent;
        border: none;
        padding: 0 1;
    }

    #category-list > ListItem {
        padding: 0 1;
        color: #cbd5e1;
    }

    #category-list > ListItem.--highlight {
        background: #1e3a5f;
        color: #e0f2fe;
        text-style: bold;
    }

    #main {
        width: 1fr;
        padding: 1 2;
    }

    #section-title {
        color: #f8fafc;
        text-style: bold;
        margin-bottom: 1;
        text-align: left;
    }

    #snippets {
        height: 1fr;
        scrollbar-background: #0f1419;
        scrollbar-color: #334155;
        scrollbar-color-hover: #7dd3fc;
    }

    SnippetCard {
        margin-bottom: 1;
        padding: 1 2;
        background: #151c27;
        border: tall #243044;
    }

    .snippet-title {
        color: #7dd3fc;
        text-style: bold;
        margin-bottom: 1;
    }

    .snippet-code {
        color: #e2e8f0;
        background: #0b1220;
        padding: 1;
    }

    #settings-dialog {
        width: 56;
        height: auto;
        max-height: 80%;
        padding: 1 2 2 2;
        background: #151c27;
        border: tall #38bdf8;
        align: center middle;
    }

    #settings-title {
        text-style: bold;
        color: #f8fafc;
        margin-bottom: 1;
    }

    .settings-hint {
        color: #94a3b8;
        margin-bottom: 1;
    }

    #language-options {
        height: auto;
        max-height: 12;
        margin-bottom: 1;
        border: tall #2a3544;
        background: #0f1419;
    }

    #settings-actions {
        height: auto;
        align: right middle;
    }

    #settings-actions Button {
        margin-left: 1;
        min-width: 10;
    }

    /* Center the modal content on screen */
    SettingsScreen {
        align: center middle;
        background: rgba(0, 0, 0, 0.55);
    }
    """

    BINDINGS = [
        Binding("q", "quit", "Quit"),
        Binding("s", "open_settings", "Settings"),
        Binding("r", "refresh", "Refresh", show=False),
        Binding("j", "cursor_down", "Down", show=False),
        Binding("k", "cursor_up", "Up", show=False),
    ]

    def __init__(self) -> None:
        super().__init__()
        settings = load_settings()
        self.language: str = settings["language"]
        self._current_category: str | None = None

    def compose(self) -> ComposeResult:
        yield Header(show_clock=True)
        with Horizontal(id="body"):
            with Vertical(id="sidebar"):
                yield Static("Categories", id="sidebar-title")
                yield Static(self._language_label(), id="language-badge")
                yield ListView(id="category-list")
            with Vertical(id="main"):
                yield Static("", id="section-title")
                yield VerticalScroll(id="snippets")
        yield Footer()

    def on_mount(self) -> None:
        self._reload_categories(select_first=True)
        self.query_one("#category-list", ListView).focus()

    def _language_label(self) -> str:
        return SUPPORTED_LANGUAGES.get(self.language, self.language)

    def _reload_categories(self, select_first: bool = False) -> None:
        list_view = self.query_one("#category-list", ListView)
        list_view.clear()
        categories = get_categories(self.language)
        for category in categories:
            list_view.append(CategoryItem(category))

        badge = self.query_one("#language-badge", Static)
        badge.update(self._language_label())

        ref = get_reference(self.language)
        self.sub_title = f"{ref['name']} · press s for settings"

        if categories and select_first:
            list_view.index = 0
            self._show_category(categories[0])
        elif self._current_category in categories:
            list_view.index = categories.index(self._current_category)
            self._show_category(self._current_category)
        elif categories:
            list_view.index = 0
            self._show_category(categories[0])

    def _show_category(self, category: str) -> None:
        self._current_category = category
        title = self.query_one("#section-title", Static)
        title.update(f"{self._language_label()}  ·  {category}")

        container = self.query_one("#snippets", VerticalScroll)
        container.remove_children()
        for snippet in get_snippets(self.language, category):
            container.mount(
                SnippetCard(snippet["title"], snippet["code"])
            )
        container.scroll_home(animate=False)

    def on_list_view_selected(self, event: ListView.Selected) -> None:
        item = event.item
        if isinstance(item, CategoryItem):
            self._show_category(item.category)

    def on_list_view_highlighted(self, event: ListView.Highlighted) -> None:
        item = event.item
        if isinstance(item, CategoryItem):
            self._show_category(item.category)

    def action_open_settings(self) -> None:
        self.push_screen(SettingsScreen(self.language), self._on_settings_closed)

    def _on_settings_closed(self, language: str | None) -> None:
        if not language or language == self.language:
            return
        self.language = language
        save_settings({"language": language})
        self._current_category = None
        self._reload_categories(select_first=True)
        self.notify(
            f"Language set to {SUPPORTED_LANGUAGES[language]}",
            title="Settings saved",
            severity="information",
        )

    def action_refresh(self) -> None:
        self._reload_categories(select_first=False)

    def action_cursor_down(self) -> None:
        list_view = self.query_one("#category-list", ListView)
        list_view.action_cursor_down()

    def action_cursor_up(self) -> None:
        list_view = self.query_one("#category-list", ListView)
        list_view.action_cursor_up()


def run() -> None:
    CheethosApp().run()


if __name__ == "__main__":
    run()
