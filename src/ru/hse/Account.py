from typing import Optional

from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.OperationResponse import OperationResponse as Response


class Account:
    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self.active_session = None

    def get_login(self) -> str:
        return self.login

    def get_active_session(self):
        return self.active_session

    @staticmethod
    def _normalize(response, simple_responses, numeric_codes):
        if response.code in simple_responses:
            return simple_responses[response.code]
        if response.code == Response.UNDEFINED_ERROR:
            return response
        if response.code in numeric_codes and isinstance(response.body, float):
            return Response(response.code, response.body)
        return Response(Response.INCORRECT_RESPONSE, response)

    def withdraw(self, amount):
        if self.storage is None:
            return Response.CONNECTION_ERROR_RESPONSE
        if self.active_session is None:
            return Response.NOT_LOGGED_RESPONSE
        response = self.storage.withdraw(self.login, self.active_session, amount)
        return self._normalize(
            response,
            {
                Response.CONNECTION_ERROR: Response.CONNECTION_ERROR_RESPONSE,
                Response.INCORRECT_SESSION: Response.INCORRECT_SESSION_RESPONSE,
                Response.NOT_LOGGED: Response.NOT_LOGGED_RESPONSE,
            },
            {Response.NO_MONEY, Response.SUCCEED},
        )

    def deposit(self, amount):
        if self.storage is None:
            return Response.CONNECTION_ERROR_RESPONSE
        if self.active_session is None:
            return Response.NOT_LOGGED_RESPONSE
        response = self.storage.deposit(self.login, self.active_session, amount)
        return self._normalize(
            response,
            {
                Response.CONNECTION_ERROR: Response.CONNECTION_ERROR_RESPONSE,
                Response.NOT_LOGGED: Response.NOT_LOGGED_RESPONSE,
            },
            {Response.SUCCEED},
        )

    def get_balance(self):
        if self.storage is None:
            return Response.CONNECTION_ERROR_RESPONSE
        if self.active_session is None:
            return Response.NOT_LOGGED_RESPONSE
        response = self.storage.get_balance(self.login, self.active_session)
        return self._normalize(
            response,
            {
                Response.CONNECTION_ERROR: Response.CONNECTION_ERROR_RESPONSE,
                Response.NOT_LOGGED: Response.NOT_LOGGED_RESPONSE,
                Response.INCORRECT_SESSION: Response(Response.INCORRECT_SESSION),
            },
            {Response.SUCCEED},
        )

    def init_data_storage(self, accounts_data):
        self.storage = accounts_data
