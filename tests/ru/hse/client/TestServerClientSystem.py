import os
import time
import requests
import pytest
from subprocess import Popen, PIPE, TimeoutExpired
from pathlib import Path
from uuid import uuid4

from ru.hse.client.Client import Client
from ru.hse.OperationResponse import OperationResponse


def _wait_ready(process, url: str, timeout_s: float = 30.0) -> None:
    deadline = time.monotonic() + timeout_s
    credentials = {"login": f"probe_{uuid4().hex}", "password": "invalid"}
    while time.monotonic() < deadline:
        if process.poll() is not None:
            raise RuntimeError(f"Java server exited with {process.returncode}")
        try:
            response = requests.post(f"{url}/login", json=credentials, timeout=1)
            if response.ok and (
                OperationResponse.from_string(response.text).code
                == OperationResponse.NO_USER_INCORRECT_PASSWORD
            ):
                return
        except requests.RequestException:
            time.sleep(0.1)
            continue
        time.sleep(0.1)
    raise RuntimeError(f"Server API not ready at {url} within {timeout_s}s")


class TestServerClientSystem:
    @pytest.fixture(scope="module", autouse=True)
    def server_for_tests(self):
        server_url = os.getenv("SERVER_URL")
        if server_url:
            yield "external-server"
            return

        project_root = Path(__file__).resolve().parents[4]
        server_dir = project_root / "server"
        jar_path = server_dir / "HomeTask04Java.jar"

        process = Popen(
            ["java", "-jar", jar_path.name],
            cwd=str(server_dir),
            stdin=PIPE,
            stdout=PIPE,
            stderr=PIPE,
            text=True,
        )

        try:
            _wait_ready(process, "http://localhost:7000")
            yield "local-server"
        finally:
            try:
                process.communicate(input="stop\n", timeout=5)
            except TimeoutExpired:
                process.terminate()
                try:
                    process.communicate(timeout=3)
                except TimeoutExpired:
                    process.kill()
                    process.communicate()

    def setup_method(self):
        self.client = Client(os.getenv("SERVER_URL", "http://localhost:7000"), None)

    def test_client_register_success(self):
        #arrange
        rand_value = uuid4().hex[:16]
        login = f"loginRegisterCorrect_{rand_value}"

        #act
        account = self.client.register(login, "somePassword")

        #assert
        assert account is not None
        assert account.active_session is not None

        self.client.logout(account)

    def test_client_login_success(self):
        #arrange
        rand_value = uuid4().hex[:16]
        login = f"loginCorrectForRelogin_{rand_value}"
        account = self.client.register(login, "somePassword")
        self.client.logout(account)

        #act
        account = self.client.login(login, "somePassword")

        #assert
        assert account is not None
        assert account.active_session is not None

        self.client.logout(account)
