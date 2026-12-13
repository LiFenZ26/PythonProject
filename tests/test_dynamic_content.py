from pages.dynamic_content_page import DynamicContentPage
from ui.page_actions import PageActions


def test_dynamic_content(page):
    url = "http://the-internet.herokuapp.com/dynamic_content"
    PageActions(page).goto(url)
    dynamic_content_page = DynamicContentPage(page)
    while not dynamic_content_page.has_duplicate_images():
        page.reload()
    actual_result = dynamic_content_page.has_duplicate_images()

    assert actual_result, (
        f"Expected: True, actual: {actual_result}"
    )
