# Testing provisioned DAMASK environments

Use the public provisioning CLI with a provisioning-capable HPCFlow installed.
The following Bash example provisions the same DAMASK 3.1.0 solver and parser as
demo CI, without modifying your usual MatFlow configuration:

```bash
config_dir=$(mktemp -d)
matflow --config-dir "$config_dir" env provision damask_env --specifier version 3.1.0 --method docker
matflow --config-dir "$config_dir" env provision damask_parse_env --specifier version 3.1.0
source_file=$(matflow --config-dir "$config_dir" env info source_file -n damask_env)
matflow test --file demo_workflows/test_demo_workflows.py --demo-workflows --configure-python-env --with-env-source "$source_file"
```

Docker must be running Linux containers; initial provisioning needs network
access. For development checkouts, add `--editable /path/to/matflow --editable
/path/to/hpcflow` to the parser provisioning command. For release candidates,
use repeatable `--wheel PATH` options instead and install the same wheels in the
test runner before provisioning. Without overrides, provisioning uses the
published MatFlow and HPCFlow versions matching the runner.

On Windows, if local PowerShell policy blocks workflow scripts, set
`$env:PSExecutionPolicyPreference = 'Bypass'` in the terminal running pytest.
This affects only that process and its children.

The test loads the supplied environments in its isolated config and checks the
demo's stress-strain results. It does not install or reprovision software.
Do not pass `--save-reference` when checking the regression.

Demo CI builds a MatFlow wheel and, for a Git dependency or manual `hpcflow-ref`
override, an HPCFlow wheel. Demo CI and the release gate pass those candidate
wheels to the CLI and set `--root` outside pytest's uploaded directories.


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

For each role, the tests provision once, check verification, then launch the
managed Python. Gmsh generates a small 2D mesh; the PyVista/VTK test writes
a synthetic tetrahedral Exodus file and parses
its geometry through MatFlow's actual `parse_exodus` script. No renderer, GUI or
Proteus process is launched. These are runtime/format smoke tests, not validation
of full finite-element results. Native failures are test failures rather than
silently skipped checks. On Windows the tests have passed; Linux wheel-only
resolution has passed but native execution remains to validate on the target.
