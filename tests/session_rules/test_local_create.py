"""Local session creation retries must distinguish corrupt receipts from changed requests."""

import pytest

from persistence.core.errors import AuthorityRefusal
from session_rules.local_create import refused_retry_detail, same_create_retry


@pytest.mark.parametrize("saved", ['{"text":"private",', '["private"]', "null", None])
def test_corrupt_saved_request_refuses_retry_as_storage_error(saved):
    policy = {"request_json": saved}
    retry = '{"text":"hi","route":"r"}'

    for check in (same_create_retry, refused_retry_detail):
        with pytest.raises(AuthorityRefusal) as caught:
            check(policy, retry, {})
        assert caught.value.reason == "storage_unavailable"
        assert caught.value.field == "request_json"
        assert "private" not in caught.value.detail
