import pytest
import warnings

def test_greater():
    x = 3
    assert x > 2
    
def test_less():
    x = 5
    assert x < 6
    
def test_greater_than():
    x = 20
    assert x >= 15
    
def test_less_than():
    x = 15
    assert x <= 24
    
def test_equal():
    x = 20
    assert x == 20