import pytest

from generator.generator import generated_file_info

@pytest.fixture
def test_file_txt(tmp_path):

    file_path, text = generated_file_info(tmp_path)
    file_path.write_text(text, encoding='utf-8')
    
    return file_path