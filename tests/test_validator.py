import pytest

from utils.data_loader import load_test_data


test_data = load_test_data("validator_data.json")


@pytest.mark.regression
class TestInputValidator:

    @pytest.mark.smoke
    @pytest.mark.parametrize("email,expected", test_data["email"])
    def test_validate_email(self, validator, email, expected):
        assert validator.validate_email(email) == expected

    @pytest.mark.smoke
    @pytest.mark.parametrize("password,expected", test_data["password"])
    def test_validate_password(self, validator, password, expected):
        assert validator.validate_password(password) == expected

    @pytest.mark.parametrize("username,expected", test_data["username"])
    def test_validate_username(self, validator, username, expected):
        assert validator.validate_username(username) == expected

    @pytest.mark.parametrize("age,expected", test_data["age"])
    def test_validate_age(self, validator, age, expected):
        assert validator.validate_age(age) == expected

    @pytest.mark.parametrize("phone,expected", test_data["phone"])
    def test_validate_phone(self, validator, phone, expected):
        assert validator.validate_phone(phone) == expected