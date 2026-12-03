from typing import Optional

from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.OperationResponse import OperationResponse


class Account:
    def __init__(self, login: str):
        self.storage: Optional[IAccountDataSource] = None
        self.login = login
        self.active_session: Optional[int] = None

    def get_login(self) -> str:
        return self.login

    def get_active_session(self) -> Optional[int]:
        return self.active_session

    @staticmethod
    def _normalize(
        response: OperationResponse, balance_codes: set[int], session_error: bool
    ) -> OperationResponse:
        common = {
            OperationResponse.CONNECTION_ERROR: (
                OperationResponse.CONNECTION_ERROR_RESPONSE
            ),
            OperationResponse.NOT_LOGGED: OperationResponse.NOT_LOGGED_RESPONSE,
        }
        if session_error:
            common[OperationResponse.INCORRECT_SESSION] = (
                OperationResponse.INCORRECT_SESSION_RESPONSE
            )
        if response.code in common:
            return common[response.code]
        if response.code == OperationResponse.UNDEFINED_ERROR:
            return response
        if response.code in balance_codes and isinstance(response.body, float):
            return OperationResponse(response.code, response.body)
        return OperationResponse(OperationResponse.INCORRECT_RESPONSE, response)

    def withdraw(self, amount: float) -> OperationResponse:
        storage, session = self.storage, self.active_session
        if storage is None:
            return OperationResponse.CONNECTION_ERROR_RESPONSE
        if session is None:
            return OperationResponse.NOT_LOGGED_RESPONSE
        response = storage.withdraw(self.login, session, amount)
        return self._normalize(
            response, {OperationResponse.SUCCEED, OperationResponse.NO_MONEY}, True
        )

    def deposit(self, amount: float) -> OperationResponse:
        storage, session = self.storage, self.active_session
        if storage is None:
            return OperationResponse.CONNECTION_ERROR_RESPONSE
        if session is None:
            return OperationResponse.NOT_LOGGED_RESPONSE
        response = storage.deposit(self.login, session, amount)
        return self._normalize(response, {OperationResponse.SUCCEED}, False)

    def get_balance(self) -> OperationResponse:
        storage, session = self.storage, self.active_session
        if storage is None:
            return OperationResponse.CONNECTION_ERROR_RESPONSE
        if session is None:
            return OperationResponse.NOT_LOGGED_RESPONSE
        response = storage.get_balance(self.login, session)
        if response.code == OperationResponse.INCORRECT_SESSION:
            return OperationResponse(OperationResponse.INCORRECT_SESSION)
        return self._normalize(response, {OperationResponse.SUCCEED}, False)

    def init_data_storage(self, accounts_data: Optional[IAccountDataSource]) -> None:
        self.storage = accounts_data
