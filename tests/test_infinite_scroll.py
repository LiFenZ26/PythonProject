from pages.infinite_scroll_page import InfiniteScrollPage
from ui.page_actions import PageActions


def test_infinite_scroll(page):
    url = "http://the-internet.herokuapp.com/infinite_scroll"

    infinite_scroll_page = InfiniteScrollPage(page)
    PageActions(page).goto(url)
    infinite_scroll_page.wait_until_scrollable()

    for _ in range(10):
        previous_count = infinite_scroll_page.get_paragraphs_count()
        if previous_count >= 10:
            break
        infinite_scroll_page.scroll_to_bottom()
        infinite_scroll_page.wait_for_new_paragraph(previous_count)

    actual_count = infinite_scroll_page.get_paragraphs_count()

    assert actual_count >= 10, (
        f"Expected: at least 10 paragraphs, actual: {actual_count}"
    )
