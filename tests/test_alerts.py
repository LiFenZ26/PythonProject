from ui.page_actions import PageActions
from pages.alerts_page import AlertsPage
from faker import Faker


def test_alerts_page(page):
    url = "http://the-internet.herokuapp.com/javascript_alerts"
    fake = Faker()
    text = fake.word()

    PageActions(page).goto(url)
    alerts_page = AlertsPage(page)
    alert_text = alerts_page.accept_alert()
    assert alert_text == "I am a JS Alert", (
        f"Expected: I am a JS Alert, actual: {alert_text}"
    )
    actual_result = alerts_page.get_result()
    assert actual_result == "You successfully clicked an alert", (
        f"Expected: You successfully clicked an alert, actual: {actual_result}"
    )
    confirm_text = alerts_page.accept_confirm()
    assert confirm_text == "I am a JS Confirm", (
        f"Expected: I am a JS Confirm, actual: {confirm_text}"
    )
    actual_result = alerts_page.get_result()
    assert actual_result == "You clicked: Ok", (
        f"Expected: You clicked: Ok, actual: {actual_result}"
    )
    prompt_text = alerts_page.accept_prompt(text)
    assert prompt_text == "I am a JS prompt", (
        f"Expected: I am a JS prompt, actual: {prompt_text}"
    )
    actual_result = alerts_page.get_result()
    assert actual_result == f"You entered: {text}", (
        f"Expected: You entered: {text}, actual: {actual_result}"
    )
