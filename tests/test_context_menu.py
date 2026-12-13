from pages.context_menu_page import ContextMenuPage
from ui.page_actions import PageActions


def test_context_menu(page):
    url = "http://the-internet.herokuapp.com/context_menu"
    PageActions(page).goto(url)
    context_auth_page = ContextMenuPage(page)
    context_auth = context_auth_page.open_context_menu()
    assert context_auth == "You selected a context menu", (
        f"Expected: You selected a context menu, actual: {context_auth}"
    )
