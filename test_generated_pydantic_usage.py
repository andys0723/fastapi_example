import pytest
from app.base import CamelModel

def test_camel_model_alias_generation():
    class TestModel(CamelModel):
        first_name: str
        last_name: str

    instance = TestModel(first_name="John", last_name="Doe")

    assert instance.first_name == "John"
    assert instance.last_name == "Doe"
    assert instance.dict() == {"firstName": "John", "lastName": "Doe"}