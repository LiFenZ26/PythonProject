from pages.download_page import DownloadPage
from ui.page_actions import PageActions


def test_download(page):
    url = "http://the-internet.herokuapp.com/download"

    PageActions(page).goto(url)
    download_page = DownloadPage(page)
    file_name = download_page.get_file_name(2)
    download_name = download_page.download_file(2)
    assert file_name == download_name, (
        f"Expected: {file_name}, actual: {download_name}")
