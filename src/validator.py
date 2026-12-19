import re


class InputValidator:

    def validate_email(self, email):
        if not isinstance(email, str):
            return False

        pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"

        return bool(re.fullmatch(pattern, email))

    def validate_password(self, password):
        if not isinstance(password, str):
            return False

        if len(password) < 8:
            return False

        if not re.search(r"[A-Z]", password):
            return False

        if not re.search(r"[a-z]", password):
            return False

        if not re.search(r"[0-9]", password):
            return False

        if not re.search(r"[!@#$%^&*]", password):
            return False

        return True

    def validate_username(self, username):
        if not isinstance(username, str):
            return False

        if not 3 <= len(username) <= 20:
            return False

        return bool(re.fullmatch(r"[A-Za-z0-9_]+", username))

    def validate_age(self, age):
        if type(age) is not int:
            return False

        return 18 <= age <= 60

    def validate_phone(self, phone):
        if not isinstance(phone, str):
            return False

        return bool(re.fullmatch(r"[6-9][0-9]{9}", phone))