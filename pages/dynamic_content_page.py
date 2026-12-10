from playwright.sync_api import Page
from ui.multi_web_element import MultiWebElement


class DynamicContentPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.images = MultiWebElement(
            page=page,
            locator=page.locator(".large-2 img"),
            description="Dynamic Content -> Images",
        )

    def get_images_src(self) -> list[str]:
        image_list = []

        for index in range(self.images.count()):
            image = self.images.nth(index)
            src = image.get_attribute("src")
            image_list.append(src)

        return image_list

    def has_duplicate_images(self) -> bool:
        images = self.get_images_src()
        return len(images) != len(set(images))
