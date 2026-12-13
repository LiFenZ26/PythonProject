from playwright.sync_api import Page
from ui.web_element import WebElement


class SliderPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.slider = WebElement(
            self.page.locator('input[type="range"]'),
            description="Slider page -> slider"
        )
        self.value = WebElement(
            self.page.locator("#range"),
            description="Slider page -> value"
        )

    def get_slider_settings(self) -> tuple[float, float, float]:
        min_value = float(self.slider.get_attribute("min"))
        max_value = float(self.slider.get_attribute("max"))
        step = float(self.slider.get_attribute("step"))

        return min_value, max_value, step

    def set_value(self, value: float) -> None:
        min_value, max_value, step = self.get_slider_settings()
        press_count = round((value - min_value) / step)
        self.slider.press("Home")
        for i in range(press_count):
            self.slider.press("ArrowRight")

    def get_value(self) -> str:
        return self.value.get_inner_text()
