import pytest

from generator.generator import generated_file_info

@pytest.fixture
def test_file_txt():
    path, text = generated_file_info()
    with path.open('w') as file:
        file.write(text)

    yield path

    path.unlink()