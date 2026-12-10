from pages.upload_page import UploadPage
from ui.page_actions import PageActions


def test_upload(page, upload_file):
    url = "http://the-internet.herokuapp.com/upload"
    PageActions(page).goto(url)
    upload_page = UploadPage(page)
    upload_page.upload_file(upload_file)

    actual_message = upload_page.get_success_message()
    assert actual_message == "File Uploaded!", (
        f"Expected: File Uploaded!, actual: {actual_message}"
    )
    actual_file_name = upload_page.get_uploaded_file_name()
    assert actual_file_name == upload_file.name, (
        f"Expected: {upload_file.name}, actual: {actual_file_name}"
    )
