import pytest
from app.base import CamelModel

def test_camel_model_alias():
    # Create an instance of CamelModel with snake_case field names
    model = CamelModel(some_field="value", another_field=123)
    
    # Assert that the values are correctly assigned
    assert model.some_field == "value"
    assert model.another_field == 123
    
    # Assert that the aliases work as expected
    assert model.dict(by_alias=True) == {'someField': 'value', 'anotherField': 123}