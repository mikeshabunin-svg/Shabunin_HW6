from unittest.mock import Mock, patch

import pytest
import requests

from ru.hse.Account import Account
from ru.hse.OperationResponse import OperationResponse as R
from ru.hse.client.AccountManager import AccountManager
from ru.hse.client.ApiClient import ApiClient


@pytest.mark.parametrize(
    "wire, code, body", [("0", 0, None), ("0|1|a|b", 0, "a|b"), ("bad", 5, "bad")]
)
def test_parse_response(wire, code, body):
    response = R.from_string(wire)
    assert (response.code, response.body) == (code, body)


def test_nested_response_and_string():
    original = R(R.INCORRECT_RESPONSE, R(R.SUCCEED, "test"))
    decoded = R.from_string(original.to_result_string())
    assert decoded.code == R.INCORRECT_RESPONSE
    assert decoded.body.body == "test"
    assert str(R(R.SUCCEED, "ok")) == "SUCCEED[ok]"


@pytest.mark.parametrize(
    "method, path, args",
    [
        ("withdraw", "/account/withdraw", ("user", 1, 2.0)),
        ("deposit", "/account/deposit", ("user", 1, 2.0)),
        ("get_balance", "/account/balance", ("user", 1)),
        ("register", "/register", ("user", "example")),
        ("login", "/login", ("user", "example")),
        ("logout", "/account/logout", ("user", 1)),
    ],
)
def test_http_requests_keep_tls_and_timeout(method, path, args):
    client = ApiClient("https://example.invalid")
    with patch("ru.hse.client.ApiClient.requests.post") as post:
        post.return_value.text = "0"
        response = getattr(client, method)(*args)
    assert response.code == R.SUCCEED
    assert post.call_args.args[0] == "https://example.invalid" + path
    assert post.call_args.kwargs.get("verify", True) is True
    assert post.call_args.kwargs["timeout"] == 10
    post.return_value.raise_for_status.assert_called_once()


def test_network_failure():
    with patch("ru.hse.client.ApiClient.requests.post", side_effect=requests.ConnectionError):
        response = ApiClient("https://example.invalid").withdraw("user", 1, 2.0)
    assert response.code == R.CONNECTION_ERROR


@pytest.mark.parametrize("host", ["example.invalid; echo marker", "-c", "a b", ""])
def test_ping_rejects_invalid_host(host):
    with patch("ru.hse.client.ApiClient.subprocess.run") as run:
        assert ApiClient("https://example.invalid").ping(host, 1) is False
    run.assert_not_called()


def test_ping_uses_argument_list_and_retries():
    with (
        patch("ru.hse.client.ApiClient.shutil.which", return_value="/bin/ping"),
        patch("ru.hse.client.ApiClient.platform.system", return_value="Linux"),
        patch("ru.hse.client.ApiClient.subprocess.run") as run,
    ):
        run.side_effect = [Mock(returncode=1), Mock(returncode=0)]
        assert ApiClient("https://example.invalid").ping("localhost", 2)
    assert run.call_count == 2
    assert run.call_args.args[0] == ["/bin/ping", "-c", "1", "localhost"]
    assert not run.call_args.kwargs.get("shell", False)


def test_account_manager_register_and_logout():
    auth, data = Mock(), Mock()
    auth.register.return_value = R(R.SUCCEED, 123)
    auth.logout.return_value = R(R.SUCCEED)
    manager = AccountManager(auth, data)
    account = manager.register("user", "example")
    assert isinstance(account, Account)
    assert account.get_active_session() == 123
    assert manager.logout(account)
    auth.logout.assert_called_once_with("user", 123)


def test_account_unexpected_balance_is_wrapped():
    data = Mock()
    data.withdraw.return_value = R(R.SUCCEED, "bad")
    account = Account("user")
    account.active_session = 1
    account.init_data_storage(data)
    result = account.withdraw(1.0)
    assert result.code == R.INCORRECT_RESPONSE
    assert result.body is data.withdraw.return_value


@pytest.mark.parametrize(
    "wire, expected",
    [
        (
            "rO0ABXNyAA5qYXZhLmxhbmcuTG9uZzuL5JDMjyPfAgABSgAFdmFsdWV4"
            "cgAQamF2YS5sYW5nLk51bWJlcoaslR0LlOCLAgAAeHAAAAAAAAAAAA==",
            0,
        ),
        (
            "rO0ABXNyABBqYXZhLmxhbmcuRG91YmxlgLPCSilr+wQCAAFEAAV2YWx1"
            "ZXhyABBqYXZhLmxhbmcuTnVtYmVyhqyVHQuU4IsCAAB4cAAAAAAAAAAA",
            0.0,
        ),
        (
            "rO0ABXNyABFqYXZhLmxhbmcuSW50ZWdlchLioKT3gYc4AgABSQAFdmFs"
            "dWV4cgAQamF2YS5sYW5nLk51bWJlcoaslR0LlOCLAgAAeHAAAAAA",
            0,
        ),
    ],
)
def test_java_boxed_numeric_decoding(wire, expected):
    response = R.from_string("0|2|" + wire)
    assert response.code == R.SUCCEED
    assert type(response.body) is type(expected)
    assert response.body == expected


def test_zero_session_is_valid():
    auth, data = Mock(), Mock()
    auth.register.return_value = R(R.SUCCEED, 0)
    auth.logout.return_value = R(R.SUCCEED)
    manager = AccountManager(auth, data)
    account = manager.register("user", "example")
    assert isinstance(account, Account)
    assert account.active_session == 0
    assert manager.logout(account)
    auth.logout.assert_called_once_with("user", 0)
