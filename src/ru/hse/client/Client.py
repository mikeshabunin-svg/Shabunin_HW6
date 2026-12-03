from typing import Optional

from ru.hse.Account import Account
from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.OperationException import OperationException
from ru.hse.OperationResponse import OperationResponse
from ru.hse.client.AccountManager import AccountManager
from ru.hse.client.ApiClient import ApiClient


class Client:
    def __init__(
        self,
        auth_source: str | IAuthorizationSource,
        data_source: Optional[IAccountDataSource],
    ):
        if isinstance(auth_source, str) and data_source is None:
            base_api_client = ApiClient(auth_source)
            self.account_manager = AccountManager(base_api_client, base_api_client)
        elif isinstance(auth_source, str):
            raise OperationException(OperationResponse(OperationResponse.NULL_ARGUMENT))
        else:
            self.account_manager = AccountManager(auth_source, data_source)

    def get_account_manager(self) -> AccountManager:
        return self.account_manager

    def _handle_exceptions(self, start: int, fatal_codes: set[int]) -> None:
        for exc in self.account_manager.get_exceptions()[start:]:
            if exc.response.code in fatal_codes:
                raise exc
            print(exc)

    def register(
        self, login: Optional[str], password: Optional[str]
    ) -> Optional[Account]:
        size = len(self.account_manager.get_exceptions())
        account = self.account_manager.register(login, password)
        if account is None:
            self._handle_exceptions(
                size,
                {
                    OperationResponse.NULL_ARGUMENT,
                    OperationResponse.ALREADY_INITIATED,
                    OperationResponse.UNDEFINED_ERROR,
                    OperationResponse.CONNECTION_ERROR,
                },
            )
        return account

    def login(self, login: Optional[str], password: Optional[str]) -> Optional[Account]:
        size = len(self.account_manager.get_exceptions())
        account = self.account_manager.login(login, password)
        if account is None:
            self._handle_exceptions(
                size,
                {
                    OperationResponse.NULL_ARGUMENT,
                    OperationResponse.UNDEFINED_ERROR,
                    OperationResponse.CONNECTION_ERROR,
                    OperationResponse.ALREADY_LOGGED,
                    OperationResponse.NO_USER_INCORRECT_PASSWORD,
                },
            )
        return account

    def logout(self, account: Optional[Account]) -> bool:
        size = len(self.account_manager.get_exceptions())
        result = self.account_manager.logout(account)
        if not result:
            self._handle_exceptions(
                size,
                {
                    OperationResponse.UNDEFINED_ERROR,
                    OperationResponse.NULL_ARGUMENT,
                    OperationResponse.NOT_LOGGED,
                    OperationResponse.INCORRECT_SESSION,
                    OperationResponse.CONNECTION_ERROR,
                },
            )
        return result

    @staticmethod
    def _balance_result(response: OperationResponse) -> float:
        if response.code == OperationResponse.SUCCEED:
            return response.body
        if response.code == OperationResponse.INCORRECT_RESPONSE:
            print(response)
        else:
            raise OperationException(response)
        return float("nan")

    @staticmethod
    def get_balance(account: Account) -> float:
        return Client._balance_result(account.get_balance())

    @staticmethod
    def withdraw(account: Account, amount: float) -> float:
        return Client._balance_result(account.withdraw(amount))

    @staticmethod
    def deposit(account: Account, amount: float) -> float:
        return Client._balance_result(account.deposit(amount))
