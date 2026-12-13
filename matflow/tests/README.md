# Testing provisioned DAMASK environments

Use the existing demo regression with a provisioning-capable HPCFlow checkout
installed in your test runner. Install MatFlow and HPCFlow in editable mode using
your normal development setup; the pytest fixture does not install the runner.

```console
python -m pytest -p matflow.pytest_plugin matflow/tests/demo_workflows/test_demo_workflows.py::test_damask_input_files --demo-workflows --configure-python-env --provision-damask --editable /path/to/matflow --editable /path/to/hpcflow
```

The same options work with `matflow test`. Docker must be running Linux containers;
initial provisioning needs network access. On Windows, if local PowerShell policy
blocks workflow scripts, set `$env:PSExecutionPolicyPreference = 'Bypass'` in the
terminal running pytest. This affects only that process and its children.

The session fixture provisions Docker DAMASK 3.1.0 and its matching UV parser
installation. The optional editable paths select development code in the parser;
without them, it installs the published versions from the lock. It provisions each
environment twice and checks verification, installation reuse, and duplicate
registration before the existing workflow and stress-strain assertions run.
Failures are test errors, not skips. Scientific reference data and tolerances are
unchanged. Do not pass `--save-reference` when checking the regression.

By default, installations and JSON reports are kept under pytest's temporary
base directory, alongside the generated workflow. Pass `--provisioning-root PATH`
to retain installations and download caches between sessions; reports still go
in the pytest temporary directory. Configuration uses the suite's existing
isolated configuration fixture. Avoid supplying competing DAMASK definitions
through `--with-env-source` when enabling provisioning.

Without `--provision-damask`, the test continues using environments supplied via
`--with-env-source` as before. Ordinary unit tests do not provision anything.

The existing **Test demo workflows** GitHub Actions workflow accepts an optional
`hpcflow-ref` when dispatched manually. Supply a pushed provisioning-capable SDK
ref to run the same pytest path with both checkouts editable. Until that SDK is
available on the normal release/development dependency, pull requests retain the
existing environment setup. Once it is available, provisioning can become the
default CI path without a separate runner script or duplicated scientific test.
