from pages.slider_page import SliderPage
from ui.page_actions import PageActions
import random

def test_page_slider(page):
    url = "http://the-internet.herokuapp.com/horizontal_slider"
    PageActions(page).goto(url)
    slider_page = SliderPage(page)

    min_value, max_value, step = slider_page.get_slider_settings()
    max_steps = int((max_value - min_value) / step)
    press_count = random.randint(1, max_steps - 1)

    expected_value = min_value + press_count * step
    slider_page.set_value(expected_value)
    actual_value = float(slider_page.get_value())

    assert expected_value == actual_value, (
        f"Expected: {expected_value}, actual: {actual_value}")
