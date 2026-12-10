from playwright.sync_api import Page
from ui.web_element import WebElement
from ui.multi_web_element import MultiWebElement


class HoversPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.users = MultiWebElement(
            page=page,
            locator=page.locator(".figure"),
            description="Hovers -> Users",
        )

    def get_users_count(self) -> int:
        users_count = self.users.count()
        return users_count

    def hover_user(self, index: int):
        user = self.users.nth(index)
        user.hover()

        name = WebElement(
            locator=self.page.locator(".figure").nth(index).locator(".figcaption h5"),
            description="Hovers -> User name",
        )
        return name.get_inner_text()
