# Topic: Mocking with Unittest Mock

from unittest.mock import MagicMock
api = MagicMock()
api.get_user.return_value = {"id": 1}
print(api.get_user(1))
api.get_user.assert_called_with(1)

# Logic:
# MagicMock replaces external dependencies in tests and records how they were called.
