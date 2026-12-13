from pages.basic_auth_page import BasicAuthPage
from ui.page_actions import PageActions
from utils.url_utils import embed_credentials_in_url


def test_basic_auth(page):
    url = "http://the-internet.herokuapp.com/basic_auth"
    username = "admin"
    password = "admin"
    url_with_credentials = embed_credentials_in_url(
        url, username, password
    )

    PageActions(page).goto(url_with_credentials)

    basic_auth_page = BasicAuthPage(page)
    message = basic_auth_page.get_message()

    assert message == "Congratulations! You must have the proper credentials.", (
        f"Expected: Congratulations! You must have the proper credentials., actual: {message}"
    )
