import os
import pytest
from HW_22.app import process_files
from HW_22.app import read_config
from HW_22.app import generate_password

# task 1.1

def test_book_pages(book_data):
    assert book_data['pages'] > 300


# task 1.2


def test_add_fourth_number(temp_list):
    temp_list.append(4)
    assert len(temp_list) == 4


# task 1.3

@pytest.mark.usefixtures('env_setup')
def test_app_mode():
    assert os.environ["APP_MODE"] == "testing"


# task 1.4

def test_users_endpoint(users_endpoint):
    assert users_endpoint == "https://example.com/users"


# task 1.5

def test_is_even(number):
    assert number % 2 == 0


# task 1.6

def test_temp_file(tmp_path):
    file = tmp_path / 'hello.txt'
    file.write_text('Pytest is awesome')

    assert file.exists()
    assert file.read_text() == 'Pytest is awesome'


# task 2.1

def test_process_files(mocker):
    mock = mocker.patch('HW_22.app.time.sleep')
    result = process_files()
    assert result == 'processed'
    mock.assert_called_once_with(3)


# task 2.2

def test_read_config(mocker):
    mock_file = mocker.patch('HW_22.app.open')
    mock_file.return_value.__enter__.return_value.read.return_value = "host=localhost"
    result = read_config('config.txt')
    mock_file.assert_called_once_with('config.txt', 'r')
    assert result == "host=localhost"


# task 2.3

def test_generate_password(mocker):
    mock_random = mocker.patch('HW_22.app.random.choice', side_effect=list("aaaabbbb"))
    result = generate_password()
    assert result == 'aaaabbbb'
    assert mock_random.call_count == 8
    mock_random.assert_called_with('abc123')
