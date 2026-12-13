from playwright.sync_api import Page
from ui.multi_web_element import MultiWebElement


class DownloadPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.files = MultiWebElement(
            page=page,
            locator=page.locator(".example a"),
            description="Download -> Files",
        )

    def get_file_name(self, index: int) -> str:
        return self.files.nth(index).get_inner_text()

    def download_file(self, index: int) -> str:
        with self.page.expect_download() as download_info:
            self.files.nth(index).click()
        download = download_info.value
        return download.suggested_filename
