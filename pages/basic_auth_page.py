from playwright.sync_api import Page
from ui.web_element import WebElement


class BasicAuthPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.message = WebElement(
            self.page.locator("#content p"),
            description="Basic auth -> Message")

    def get_message(self) -> str:
        return self.message.get_inner_text()
