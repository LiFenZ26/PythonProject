from pages.windows_page import WindowsPage
from ui.page_actions import PageActions


def test_windows(page):
    url = "http://the-internet.herokuapp.com/windows"
    PageActions(page).goto(url)
    windows_page = WindowsPage(page)
    new_page = windows_page.open_new_window()
    actual_text = windows_page.get_new_window_text(new_page)
    assert actual_text == "New Window", (
        f"Expected: New Window , actual: {actual_text}"
    )
    second_new_page = windows_page.open_new_window()
    actual_text = windows_page.get_new_window_text(second_new_page)
    assert actual_text == "New Window", (
        f"Expected: New Window , actual: {actual_text}"
    )
    new_page.close()
    second_new_page.close()
    count = windows_page.get_windows_count()
    assert count == 1, (
        f"Expected: 1 , actual: {count}"
    )
