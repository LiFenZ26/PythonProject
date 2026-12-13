from playwright.sync_api import Page
from ui.web_element import WebElement


class NewWindowPage:
    def __init__(self, page: Page) -> None:
        self.title = WebElement(
            page.locator("h3"),
            description="New Window -> Title"
        )

    def get_text(self) -> str:
        return self.title.get_inner_text()
