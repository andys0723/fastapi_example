import pytest
from app.base import CamelModel

def test_camel_model():
    data = {
        'first_name': 'John',
        'last_name': 'Doe'
    }
    
    model = CamelModel(**data)
    
    assert model.first_name == 'John'
    assert model.last_name == 'Doe'
    assert model.dict() == {'firstName': 'John', 'lastName': 'Doe'}