from playwright.sync_api import Page


class InfiniteScrollPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.paragraphs = page.locator(".jscroll-added")

    def wait_until_scrollable(self) -> None:
        self.page.wait_for_function("document.scrollingElement.scrollHeight > window.innerHeight + 100")

    def get_paragraphs_count(self) -> int:
        return self.paragraphs.count()

    def scroll_to_bottom(self) -> None:
        self.paragraphs.last.scroll_into_view_if_needed()

    def wait_for_new_paragraph(self, previous_count: int) -> None:
        self.paragraphs.nth(previous_count).wait_for(state="attached")

        loading = self.page.locator(".jscroll-loading")
        loading.wait_for(state="hidden")
