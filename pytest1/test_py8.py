import pytest

@pytest.fixture
def user():
    return {"name" : "kabeer","age" : 22}

    
def test_user(user):
    assert user["name"] == "kabeer"
    
def test_age(user):
    assert user["age"] == 22