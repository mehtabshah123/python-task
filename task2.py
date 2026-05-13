
class EmailValidator:
    def validate(self, value):
        return "@" in value and "." in value


class PasswordValidator:
    def validate(self, value):
        return len(value) >= 8


class Validator:
    def __init__(self, strategy):
        self.strategy = strategy

    def set_strategy(self, strategy):
        self.strategy = strategy

    def validate(self, value):
        return self.strategy.validate(value)


validator = Validator(EmailValidator())

print("Email Validation:",
      validator.validate("test@gmail.com"))

validator.set_strategy(PasswordValidator())

print("Password Validation:",
      validator.validate("mypassword123"))