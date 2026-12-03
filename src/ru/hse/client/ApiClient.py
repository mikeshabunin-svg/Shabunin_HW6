import ipaddress
import platform
import re
import shutil
import subprocess  # nosec B404 - required for ICMP ping; no shell
from typing import Any

import requests

from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.OperationResponse import OperationResponse


class ApiClient(IAccountDataSource, IAuthorizationSource):
    def __init__(self, url: str):
        self.connection_uri = url

    def _post(self, path: str, body: dict[str, Any]) -> OperationResponse:
        try:
            response = requests.post(
                f"{self.connection_uri}{path}",
                json=body,
                headers={"Content-Type": "application/json"},
                timeout=10,
            )
            response.raise_for_status()
            return OperationResponse.from_string(response.text)
        except requests.ConnectionError as exc:
            return OperationResponse(OperationResponse.CONNECTION_ERROR, str(exc))
        except Exception as exc:
            return OperationResponse(OperationResponse.UNDEFINED_ERROR, str(exc))

    def withdraw(self, login: str, session: int, balance: float) -> OperationResponse:
        return self._post(
            "/account/withdraw", {"login": login, "session": session, "amount": balance}
        )

    def deposit(self, login: str, session: int, balance: float) -> OperationResponse:
        return self._post(
            "/account/deposit", {"login": login, "session": session, "amount": balance}
        )

    def get_balance(self, login: str, session: int) -> OperationResponse:
        return self._post("/account/balance", {"login": login, "session": session})

    def register(self, login: str, password: str) -> OperationResponse:
        return self._post("/register", {"login": login, "password": password})

    @staticmethod
    def _valid_host(host: str) -> bool:
        try:
            ipaddress.ip_address(host)
            return True
        except ValueError:
            return re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9.-]{0,252}", host) is not None

    @staticmethod
    def _ping_once(executable: str, count_flag: str, host: str) -> bool:
        try:
            result = subprocess.run(  # nosec B603 - validated host, no shell
                [executable, count_flag, "1", host],
                capture_output=True,
                timeout=5,
                check=False,
            )
            return result.returncode == 0
        except (OSError, subprocess.TimeoutExpired):
            return False

    def ping(self, host: str, retry_count: int) -> bool:
        if not self._valid_host(host):
            return False
        executable = shutil.which("ping")
        if executable is None:
            return False
        count_flag = "-n" if platform.system() == "Windows" else "-c"
        for _ in range(max(1, retry_count)):
            if self._ping_once(executable, count_flag, host):
                return True
        return False

    def login(self, login: str, password: str) -> OperationResponse:
        return self._post("/login", {"login": login, "password": password})

    def logout(self, login: str, active_session: int) -> OperationResponse:
        return self._post(
            "/account/logout", {"login": login, "session": active_session}
        )
