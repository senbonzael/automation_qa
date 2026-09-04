import pytest

from generator.generator import generated_book, generated_person

@pytest.fixture
def person():
    return generated_person()


@pytest.fixture
def book():
    return generated_book()
