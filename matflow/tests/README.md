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
without them, it installs the exact submitting application/SDK versions from PyPI. It provisions each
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

For a release candidate, replace editable overrides with repeatable `--wheel PATH`
options pointing to candidate MatFlow/HPCFlow wheels. Install those same wheels in
the runner first; application/version checks remain enabled. Third-party locks do
not contain either application, so this also tests unpublished candidate versions.
The normal release workflow runs this check before publication. SDK-bump PRs and
manual SDK-ref demo runs build candidate wheels and exercise the same path.


# Scientific Python provisioning checks

Offline catalogue/lock tests live in `test_python_environment_suite.py`. Its two
native integration tests use the normal pytest suite and explicitly opt in to
provisioning; no maintained standalone smoke-test script is required:

```console
python -m pytest -p matflow.pytest_plugin matflow/tests/test_python_environment_suite.py --integration --configure-python-env --provision-python-suite --editable /path/to/matflow --editable /path/to/hpcflow --provisioning-root /persistent/test-environments
```

Use matching `--wheel` overrides instead for release candidates. Initial runs need
network access and disk space for native Gmsh/VTK wheels. Omitting the root stores
installations under the pytest temporary directory; keep large managed caches
outside uploaded test artifacts. Configuration and reports are isolated by the
existing fixtures. Ordinary unit tests do not provision or download software.

For each new role, the tests provision twice, check verified reuse and stable
installation identity, then launch the managed Python. Gmsh generates a small 2D
mesh; the PyVista/VTK test writes a synthetic tetrahedral Exodus file and parses
its geometry through MatFlow's actual `parse_exodus` script. No renderer, GUI or
Proteus process is launched. These are runtime/format smoke tests, not validation
of full finite-element results. Native failures are test failures rather than
silently skipped checks. On Windows the tests have passed; Linux wheel-only
resolution has passed but native execution remains to validate on the target.
