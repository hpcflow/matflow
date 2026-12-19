# MatFlow Python environment locks

Generated with UV **0.13.14** for **CPython 3.12 and 3.13** (`requires-python =
">=3.12,<3.14"`). Managed installations use the newest supported interpreter:
CPython 3.13.18, or 3.12.12 for the legacy parsers (the catalogue `python` field).
Each catalogue installation lists its supported versions in `python_versions`;
these are used by `--use-current` (see below). All 3.13 pins have binary wheels for
Windows x64 and Linux x64/glibc 2.28. The DAMASK 3.0.0a7/a3 parser locks are 3.12-only,
because those parsers need NumPy < 2, which has no 3.13 wheels. The universal locks
use `python_full_version` markers where pins differ: on 3.13, NumPy 2.5.5 and
numcodecs 0.13.1 replace NumPy 1.26.4 and numcodecs 0.12.1, and DefDAP uses pandas
2.3.3. These locks contain only
third-party dependencies. MatFlow and HPCFlow are installed separately at the exact
versions of the submitting installation, without resolving dependencies again.
Provisioning records the selected wheel filenames and SHA-256 hashes. Release
validation supplies the locally built candidate wheel using `--wheel PATH`, so it
does not require an unpublished release to exist on PyPI or embed its own hash.

The existing exports have been checked for Windows x64 and Linux x64/glibc 2.28 wheel
availability. The MTEX export has been provisioned and import-checked on Windows x64;
Linux wheel availability and runtime validation remain to be checked. A dependency lock
alone does not establish full scientific compatibility.

- `python.txt`: third-party dependencies for application execution, NumPy 1.26.4 and HDF5 support.
- `formable.txt`: also Formable 0.1.22, for tensile data and fitting tasks.
- `defdap.txt`: also DefDAP 1.3.1, for EBSD/DIC processing tasks.
- `mtex.txt`: also Python MTEX 1.0.0 with its `plot` and `io` extras, for the
  `*_mtex_python` task schemas. Python 3.13 only: MTEX needs NumPy >= 2, which the
  base lock allows only on 3.13, so its extra carries a `python_version` marker.
- `gmsh.txt`: also Gmsh 4.15.2, for Python-driven mesh generation.
- `moose-processing.txt`: also PyVista 0.49.3 and locked VTK, for Exodus parsing.

Gmsh/PyVista pins were selected from the published releases:
[Gmsh](https://pypi.org/project/gmsh/4.15.2/) and
[PyVista](https://pypi.org/project/pyvista/0.49.3/). The new locks passed real Windows
provisioning/import checks, native mesh generation and synthetic Exodus parsing;
Linux checks currently establish wheel availability, not native execution.
- `damask-3.1.0.txt`: also DAMASK 3.1.0 and damask-parse 0.7.0, matching the stable solver.
- `damask-3.0.0a7.txt`: also DAMASK 3.0.0a7.post0 and damask-parse 0.2.24.
- `damask-3.0.0a3.txt`: also DAMASK 3.0.0a3.post2 and damask-parse 0.2.24.

The old parser version follows the supplied prototype. New parser releases require
stable DAMASK and cannot be substituted into these legacy environments unchanged.
Lock resolution and wheel availability do not establish that all workflow scripts
support these legacy APIs; complete workflow testing is still required.

[`pyproject.toml`](./pyproject.toml) is the authoring source. Its scientific
environment extras are mutually exclusive for resolution. [`uv.lock`](./uv.lock)
records the cross-platform resolution and artifact hashes. The flat, hashed
requirements exports are what HPCFlow provisions; provisioning does not solve
dependencies. Do not edit the generated lock or exports by hand.

## Maintain the locks

Run the generator from the MatFlow repository root, using the Python environment
with the MatFlow and HPCFlow versions you intend to provision (including their
updated package metadata if their requirements changed):

```console
python tools/update_environment_locks.py --uv /path/to/uv-0.13.14
```

The tool reads installed distribution metadata, excludes the application/SDK and
optional test dependencies, and updates the third-party roots in `pyproject.toml`.
It refreshes `uv.lock` and exports all the requirements files listed in the
script, retaining Python/platform markers and hashes. The Python 3.12.12 passed
to `uv lock` is the interpreter running resolution, not the managed default or
the only version resolved: `requires-python` defines the resolution range.
SDK-bump PR automation runs this tool after updating HPCFlow.

### Change an existing environment or dependency

- For a dependency needed by MatFlow or HPCFlow itself, change that project's
  runtime requirements and reinstall it before running the generator. Do not
  edit the UV project's generated base `dependencies` list directly.
- For a dependency needed only by an environment's tasks, edit its entry in
  `[project.optional-dependencies]`. If the environment currently shares an
  export with other roles, check whether those roles need the dependency too.
  If not, give that environment its own extra and export.
- For an intentional transitive upgrade, run `uv lock --upgrade-package NAME`
  with the pinned uv in this directory, then rerun the generator from the
  repository root. Reserve `uv lock --upgrade` for deliberate broad refreshes.
  If the current constraints prevent the upgrade, update the owning requirement.

### Add an environment or version

1. Reuse an existing installation when it already contains the required stack.
   Otherwise add an extra with the direct requirements to `pyproject.toml`,
   add it to the existing `[tool.uv]` `conflicts` group for separate stacks, and
   add its filename-to-extra mapping in
   [`tools/update_environment_locks.py`](../../../../tools/update_environment_locks.py).
2. In [`catalogue.yaml`](../catalogue.yaml), link the environment or variant to
   the installation. For a new installation, set `requirements`, the exact
   managed `python` version, supported `python_versions`, and `check_imports`
   for the modules used by its tasks. If a name has multiple variants, choose
   its default deliberately.
3. Regenerate the locks. A new Python-only role is discovered by `--all-python`
   automatically; there is no separate list to update.

### Add or change a Python interpreter

- For a new minor version, extend `requires-python` in the UV project and review
  Python markers and dependency constraints in the owning projects and extras.
  Check existing minors as well as the new one. A successful universal resolution
  does not mean every stack works on every interpreter.
- Add the minor to an installation's `python_versions` only after verifying that
  stack. Pin `python` to an exact patch release available from the SDK's pinned uv
  on the supported targets. Prefer the newer managed interpreter when validated;
  keep the older pin and document the blocker when a stack cannot move. A patch
  upgrade within an existing minor does not itself require widening
  `requires-python`. Change the generator's `--python` argument if its pinned
  interpreter is no longer in the resolution range.

### Validate and commit

1. Review the input, universal lock and export diffs. Check intended pins and
   markers for each advertised Python minor and investigate unrelated churn.
   Rerun the generator with the same application metadata and uv version to
   confirm no further changes.
2. Check that the selected artifacts are wheels on each advertised target
   (currently Windows x64 and Linux x64/glibc 2.28). Then actually provision
   affected stacks in a fresh root with the supported interpreters on the
   affected platforms. Use `--wheel PATH` for unpublished application/SDK
   candidates, and run representative workflows or native probes where relevant.
   A dry-run or a wheel-availability check is not a runtime test. For a supported
   non-default interpreter, exercise `--use-current` in a disposable environment.
3. Inspect `matflow env provision --all-python --dry-run` to confirm default
   selection and grouping. Multiple groups are fine when locks conflict.
   Commit the authoring changes, catalogue, `uv.lock`, and affected hashed
   exports together. Record any platform or workflow validation still pending.

## Scientific Python environments

`formable_env` and `defdap_env` retain the names used by existing task schemas.
`mtex_env` (Python MTEX) is separate from `matlab_env`, which configures an
existing MATLAB/MTEX toolbox installation.
Their version specifiers identify the pinned library versions. Each has its own
lock export and verifies the specific submodules used by its MatFlow task scripts,
plus the matching application installation. These locks do not change the DAMASK
stacks or the base Python export.

Formable includes its declared notebook/visualisation dependencies; DefDAP includes
its EBSD/DIC and numerical dependencies. Library imports do not prove that every
workflow or input-data format works. Full scientific workflow validation is separate.

## Docker solvers

The parent catalogue defaults `damask_env` to Docker, with explicit version selectors:

- `3.1.0`: the current stable release, using `damaskmultiphysics/damask-grid`.
- `3.0.0-alpha7` and `3.0.0-alpha3`: legacy releases using
  `eisenforschung/damask-grid`, matching existing task-schema conditions.

All three use immutable Linux/amd64 image digests, resolved from their version tags
on 2026-12-12, and declare `DAMASK_grid` as the entrypoint. No moving `latest` tag is
used during provisioning. Both the stable solver and its matching Python environment
use the `3.1.0` version selector. The legacy Python selectors remain `3.0.0a7` and
`3.0.0a3`.

Upstream: [release versions](https://damask-multiphysics.org/development/versions.html),
[Docker installation](https://damask-multiphysics.org/installation/container.html).

The HPCFlow provisioning branch adds the Docker backend. Docker must already be
available in the invoking terminal with a running Linux-container daemon. The
backend pulls an absent image, checks its digest/platform and runs its declared
`--help` readiness check before registering `damask_grid`. It does not install Docker.

Execution mounts the action's current directory at `/work`, disables container
networking and removes the container afterwards. Submitted runs set
`OMP_NUM_THREADS` from the workflow's `MATFLOW_RUN_NUM_THREADS`; when no thread
allocation is supplied, the runtime default is 1. The host-side readiness check
uses `OMP_NUM_THREADS=1`. The default is serial/single-core; workflow thread
resources can request a different count. POSIX execution maps the invoking user's
UID/GID to avoid creating root-owned workflow outputs. The image must remain
available to the Docker daemon on each machine executing tasks; login-node checks
are not compute-node verification. Docker-blocked clusters need a site-supported
alternative implementation rather than assuming Docker is available.

References: [UV locking/export](https://docs.astral.sh/uv/concepts/projects/sync/),
[Docker digest pinning](https://docs.docker.com/reference/cli/docker/image/pull/#pull-an-image-by-digest-immutable-identifier).

## Editable development checkouts

The provisioning SDK branch adds explicit source overrides for development/CI:

```console
matflow env provision damask_parse_env --specifier version 3.1.0 --editable /path/to/matflow --editable /path/to/hpcflow
```

Repeat `--editable PATH` for each Python project, including dependencies such as
Formable. Distribution names are read from `pyproject.toml`, `setup.cfg`, or a
literal `setup(name="...")` in legacy `setup.py`, without running a build. `setup SITE` accepts the same option. Overrides affect selected UV
environments, not Docker images or imported definitions. Use `--dry-run`
to inspect source paths before installing, and `--replace` when switching an
already registered environment between ordinary and editable definitions.

The dependency-only locked stack is installed first. Application/SDK wheels are
installed separately, or replaced by the requested editable checkouts using `--no-deps`. Runtime dependencies
are not resolved again; `uv pip check` must confirm compatibility. Build-system
dependencies may still be downloaded for the editable builds. Normal Python
verification and additional checks confirm the imported code comes from the
requested paths and matches the submitting application/SDK versions.

Editable installations use separate directories from ordinary locked installations.
Repeating provisioning refreshes editable metadata and verification. Source edits
are reflected without creating a new installation. Resolution records identify this
as mutable development mode and include source paths, Git revisions and dirty status
where available; they do not preserve the content of later edits or untracked files.

The `test_damask_input_files` regression consumes environments provisioned by
`matflow env provision`. Pass any editable or wheel options to the provisioning
CLI, then supply the environment source to the test with `--with-env-source`.
See the [test suite guide](../../../tests/README.md) for local and GitHub Actions
usage. The test runner must already have a provisioning-capable SDK installed;
the separate MTEX dependency/setup steps still apply.

Provisioning records are saved with each environment definition. Each submission
embeds its selected environments and those records; `environment.provisioning`
contains the recipe/lock and installation details. Its `submission` section captures
fresh Git revisions and dirty status for editable sources. It preserves the
provisioning-time details separately, but does not archive source files or patches.

## Candidate application wheels

Repeat `--wheel PATH` for MatFlow and/or HPCFlow wheels built from a release
candidate. The wheel name/version must match the submitting application, and a
package cannot be supplied as both a wheel and an editable checkout. Candidate
wheel hashes participate in installation identity; ordinary application pins
include both MatFlow and HPCFlow versions. A checksum or version mismatch fails
before registration. Reuse retains the installed wheel records and verifies the
environment again; it does not substitute a newly downloaded application build.

## Application-specific implementation classes

All DAMASK Docker entries select `type: damask-docker`. MatFlow registers that key
with `DamaskDockerProvisioner` in `matflow/environments/provisioners.py`. This class
provides the DAMASK OpenMP and network defaults on top of SDK `DockerProvisioner`.
Other containerised tools can use the generic class or register a different
subclass, with its own entrypoint, run arguments, environment variables, commands
or executable interface. Site preferences continue to select `docker` as the method.

The SDK's `EnvironmentProvisioner` contract also supports new implementation methods;
applications register classes explicitly via `env_implementation_classes`. Catalogue
selectors never import Python paths dynamically. Implementation class identity and
version are retained in fingerprints/provenance, so bump `implementation_version`
when changing a class's provisioning policy. MatFlow's frozen hook includes its
implementation module and the separate catalogue/lock data package.


## All Python environments

`matflow env provision --all-python` provisions every catalogue environment whose
implementation is a pure-Python (UV) installation, using the default versions. It
replaces the former `env_configure_python_all` and `env setup python-all`, which
now raise migration errors. Add `--dry-run` to inspect the plan.

Environments share as few installations as their locks allow. Locks are compatible
when every package resolves to the same version for the target interpreter; the
plan finds the fewest compatible groups and merges each group's lock. On 3.13
(the managed default) a single installation suffices; on 3.12, DefDAP's pandas
3.0.6 conflicts with DAMASK 3.1.0's pandas 2.3.3, so two would be needed. Each plan entry
lists the environments in its group under `shared_by`.

`--use-current` installs into the active virtual or conda environment instead of
creating managed installations. It runs `uv pip install --require-hashes` with the
merged lock; it never removes packages, but may upgrade or downgrade them. It is
refused for base interpreters and standalone executables, and requires the
interpreter's version to be in each installation's `python_versions`. Without
`--all-python`, `--use-current` applies to the named Python environments, and fails
if their locks conflict. With `--all-python`, the largest compatible group uses the
current environment, while other groups (and environments not supporting the current
Python version) use managed installations. Application packages are not installed
into the current environment; it must already provide MatFlow and HPCFlow.
`uv pip check` then checks the whole environment, including unrelated packages.

Use positional names for a subset, with `--specifier KEY VALUE` to select a
specific variant of a named environment.

`sklearn_env` shares `matflow-python` with `python_env`; the base lock already pins
scikit-learn 1.10.0 through the application's dependencies. Its import checks
include `sklearn.gaussian_process` and `skops.io`. The Gmsh and PyVista environments
use dedicated extras and exports. `moose_processing_env` identifies its PyVista
version via `pyvista_version`, not the Proteus solver version. `--all-python` does not
provision native solvers or DREAM.3D. A successful import does not establish all
scientific results or cluster shared-library availability.


## Catalogue defaults and discovery

`matflow env provision --show` lists catalogue choices without requiring local
installation paths or starting tools. `matflow env provision --info` reports the
current default provisioning/UV/cache paths; `--root PATH` previews another root.
Existing registrations may point elsewhere. Bare invocation prints help.

Use positional names (`matflow env provision gmsh_env moose_processing_env`).
Use `--source FILE_OR_URL` for a catalogue/selection manifest, and `--all` to
explicitly select all its entries. The complete built-in catalogue includes native
software requiring variables; `--all-python` is the Python-only path.
Old positional source arguments must move to `--source`.

`default: true` is a per-variant catalogue tag. DAMASK and its parser explicitly
default to 3.1.0 when no specifier constraints are given. Explicit versions win;
ambiguous partial constraints still fail. Defaults are curated, never inferred
from version ordering. Multiple defaults/non-boolean tags fail validation.
