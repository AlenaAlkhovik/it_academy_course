import pytest
import os
from HW_22.calculator import Calculator


# task 1.1

@pytest.fixture
def book_data():
    return {"title": "1984", "author": "George Orwell", "pages": 328}


# task 1.2

@pytest.fixture
def temp_list():
    temporary_list = [1, 2, 3]
    yield temporary_list
    temporary_list.clear()


# task 1.3

@pytest.fixture
def env_setup():
    os.environ["APP_MODE"] = "testing"
    yield
    del os.environ["APP_MODE"]


# task 1.4

@pytest.fixture
def base_url():
    return "https://example.com"


@pytest.fixture
def users_endpoint(base_url):
    return f"{base_url}/users"


# task 1.5

@pytest.fixture(params=[2, 4, 6, 8])
def number(request):
    return request.param

# task 1.7

@pytest.fixture
def calculator():
    return Calculator()