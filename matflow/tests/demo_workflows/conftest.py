"""Optional provisioning for the existing DAMASK scientific regression."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pytest
import matflow as mf


@pytest.fixture(scope="session")
def damask_environments(
    isolated_app_config: None,
    pytestconfig: pytest.Config,
    tmp_path_factory: pytest.TempPathFactory,
) -> None:
    """Use supplied environments normally, or provision and verify them on request.

    Reports belong to pytest's temporary directory even when installations are
    retained using --provisioning-root. Provisioning errors must fail the test.
    """
    if not pytestconfig.getoption("--provision-damask"):
        return
    reports = tmp_path_factory.mktemp("damask_provisioning")
    root_option = pytestconfig.getoption("--provisioning-root")
    root = (
        Path(root_option).expanduser().resolve() if root_option else reports / "managed"
    )
    for name, method in (("damask_env", "docker"), ("damask_parse_env", "uv")):
        options: dict[str, Any] = {
            "names": [name],
            "requirements": {name: {"version": "3.1.0"}},
            "method": method,
            "root": root,
        }
        if method == "uv":
            options["editable"] = pytestconfig.getoption("--editable")
            options["wheels"] = pytestconfig.getoption("--wheel")
        attempts = []
        for attempt in ("first", "repeat"):
            print(f"Provisioning {name}: {attempt} (reports: {reports})", flush=True)
            result = mf.app.provision_environments(**options)
            (reports / f"{name}-{attempt}.json").write_text(
                json.dumps(result, indent=2) + "\n", encoding="utf-8"
            )
            assert len(result) == 1, f"Expected one installation for {name}"
            assert result[0]["verified"], f"Verification failed for {name}"
            attempts.append(result[0])
        first, repeat = attempts
        assert repeat["status"] == "reused", f"Repeat provisioning did not reuse {name}"
        for key in ("prefix", "fingerprint"):
            assert first[key] == repeat[key], f"Repeat provisioning changed {name} {key}"
        matches = [
            env
            for env in mf.envs
            if env.name == name and env.specifiers.get("version") == "3.1.0"
        ]
        assert (
            len(matches) == 1
        ), f"Repeat provisioning registered duplicate {name} definitions"
