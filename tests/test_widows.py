from pages.windows_page import WindowsPage
from ui.page_actions import PageActions
from pages.new_window_page import NewWindowPage


def test_windows(page):
    url = "http://the-internet.herokuapp.com/windows"
    PageActions(page).goto(url)
    windows_page = WindowsPage(page)
    new_page = windows_page.open_new_window()
    new_window_page = NewWindowPage(new_page)
    actual_text = new_window_page.get_text()
    assert actual_text == "New Window", (
        f"Expected: New Window , actual: {actual_text}"
    )
    second_new_page = windows_page.open_new_window()
    second_new_window_page = NewWindowPage(second_new_page)
    actual_text = second_new_window_page.get_text()
    assert actual_text == "New Window", (
        f"Expected: New Window , actual: {actual_text}"
    )
    new_page.close()
    second_new_page.close()
    count = windows_page.get_windows_count()
    assert count == 1, (
        f"Expected: 1 , actual: {count}"
    )
