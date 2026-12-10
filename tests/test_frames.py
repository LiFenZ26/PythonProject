from pages.frames_page import FramesPage
from ui.page_actions import PageActions


def test_frames(page):
    url = "http://the-internet.herokuapp.com/nested_frames"
    PageActions(page).goto(url)
    frames_page = FramesPage(page)

    left = frames_page.get_left_text()
    assert left == "LEFT", f"Expected: LEFT, actual: {left}"
    right = frames_page.get_right_text()
    assert right == "RIGHT", f"Expected: RIGHT, actual: {right}"
    bottom = frames_page.get_bottom_text()
    assert bottom == "BOTTOM", f"Expected: BOTTOM, actual: {bottom}"
    middle = frames_page.get_middle_text()
    assert middle == "MIDDLE", f"Expected: MIDDLE, actual: {middle}"
