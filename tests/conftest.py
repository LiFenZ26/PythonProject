from pathlib import Path
import pytest
from logger import setup_logger


@pytest.fixture(scope="session", autouse=True)
def init_logger():
    setup_logger()


@pytest.fixture
def upload_file(tmp_path: Path) -> Path:
    file_path = tmp_path / "test_file.txt"
    file_path.write_text("Test file content", encoding="utf-8")
    return file_path
