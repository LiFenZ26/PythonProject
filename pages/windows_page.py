from playwright.sync_api import Page
from ui.web_element import WebElement


class WindowsPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.click_here = WebElement(
            self.page.locator('a[href="/windows/new"]'),
            description="Windows page -> click"
        )

    def open_new_window(self) -> Page:
        with self.page.expect_popup() as popup_info:
            self.click_here.click()
        return popup_info.value

    def get_windows_count(self) -> int:
        return len(self.page.context.pages)
