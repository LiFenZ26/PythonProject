from playwright.sync_api import Page
from ui.web_element import WebElement
from pathlib import Path


class UploadPage:
    def __init__(self, page: Page) -> None:
        self.page = page

        self.file_input = WebElement(
            locator=self.page.locator("#file-upload"),
            description="Upload page -> file input"
        )
        self.upload_button = WebElement(
            locator=self.page.locator("#file-submit"),
            description="Upload page -> upload button"
        )
        self.success_message = WebElement(
            locator=self.page.locator("h3"),
            description="Upload page -> success message"
        )
        self.uploaded_file_name = WebElement(
            locator=self.page.locator("#uploaded-files"),
            description="Upload page -> uploaded file name"
        )

    def upload_file(self, file_path: Path) -> None:
        self.file_input.set_input_files(Path(file_path))
        self.upload_button.click()

    def get_success_message(self) -> str:
        return self.success_message.get_inner_text()

    def get_uploaded_file_name(self) -> str:
        return self.uploaded_file_name.get_inner_text()
