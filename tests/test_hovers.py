from pages.hovers_page import HoversPage
from ui.page_actions import PageActions


def test_hover(page):
    url = "http://the-internet.herokuapp.com/hovers"
    PageActions(page).goto(url)
    hovers_page = HoversPage(page)
    user_count = hovers_page.get_users_count()
    for index in range(user_count):
        actual_name = hovers_page.hover_user(index)
        expected_name = f"name: user{index + 1}"
        assert actual_name == expected_name, (
            f"Expected: {expected_name}, actual: {actual_name}"
        )
