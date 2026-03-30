import pytest

@pytest.fixture
def input_values():
    input = 12
    return input

def test_div_3(input_values):
    assert input_values % 3 == 0
    
def tets_div_4(input_values):
    assert input_values % 4 == 0
    
    
    