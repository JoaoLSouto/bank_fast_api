class AccountNotFoundError(Exception):
    pass


class InsufficientBalanceError(Exception):
    pass


class UserNotFoundError(Exception):
    pass


class InvalidCredentialsError(Exception):
    pass


class BusinessError(Exception):
    pass
