from __future__ import annotations

import json
import pytest

from ansible.modules import getent


def test_getent_empty_split_fails_gracefully(capfd, set_module_args):
    # Arrange: set minimal args with empty split
    set_module_args({
        "database": "group",
        "split": "",
    })

    # Act/Assert: module should fail cleanly (SystemExit raised by AnsibleModule)
    with pytest.raises(SystemExit):
        getent.main()

    # Capture output and validate message
    out, _ = capfd.readouterr()
    data = json.loads(out)
    assert data["failed"] is True
    assert "'split' cannot be an empty string" in data["msg"]
