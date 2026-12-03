"""Public API entry points kept even though the library does not call itself.

This file is passed only to Vulture; it is not imported at runtime.
"""

from ru.hse.OperationException import OperationException
from ru.hse.OperationResponse import OperationResponse
from ru.hse.client.ApiClient import ApiClient
from ru.hse.client.Client import Client

Client.get_account_manager  # External inspection of the account manager.
ApiClient.ping  # Public IAuthorizationSource method; covered by regression tests.
OperationException.to_result_string  # Public wire representation of an exception.
# Published response constants are part of the original public API.
OperationResponse.ACCOUNT_MANAGER_RESPONSE
OperationResponse.NO_USER_INCORRECT_PASSWORD_RESPONSE
OperationResponse.UNDEFINED_ERROR_RESPONSE
OperationResponse.SUCCEED_RESPONSE
OperationResponse.NO_MONEY_RESPONSE
OperationResponse.ENCODING_ERROR_RESPONSE
OperationResponse.ALREADY_INITIATED_RESPONSE
OperationResponse.NULL_ARGUMENT_EXCEPTION
