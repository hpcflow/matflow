# MatFlow Python environment locks

Generated with UV **0.13.14** for **CPython 3.12.12**, using published
**MatFlow 0.6.0a11** and **HPCFlow 0.5.0**. These exact application versions must
also be used to submit workflows when application verification is enabled.
All six exports pass hashed, wheels-only installation dry runs for Windows x64
and Linux x64 with glibc 2.28. Other platforms and full workflow execution have
not been validated.

- `python.txt`: application execution, NumPy 1.26.4 and HDF5 support.
- `formable.txt`: also Formable 0.1.22, for tensile data and fitting tasks.
- `defdap.txt`: also DefDAP 1.3.1, for EBSD/DIC processing tasks.
- `damask-3.1.0.txt`: also DAMASK 3.1.0 and damask-parse 0.6.2, matching the stable solver.
- `damask-3.0.0a7.txt`: also DAMASK 3.0.0a7.post0 and damask-parse 0.2.24.
- `damask-3.0.0a3.txt`: also DAMASK 3.0.0a3.post2 and damask-parse 0.2.24.

The old parser version follows the supplied prototype. New parser releases require
stable DAMASK and cannot be substituted into these legacy environments unchanged.
Lock resolution and wheel availability do not establish that all workflow scripts
support these legacy APIs; complete workflow testing is still required.

`pyproject.toml` is the authoring source. Its scientific environment extras are mutually exclusive.
`uv.lock` records the cross-platform resolution and artifact hashes. The six flat,
hashed exports are what HPCFlow provisions; provisioning does not solve dependencies.

## Regenerate

From this directory, with UV 0.13.14:

```console
uv lock --python 3.12.12 --default-index https://pypi.org/simple
uv export --frozen --no-dev --no-emit-project --format requirements-txt --output-file python.txt
uv export --frozen --no-dev --no-emit-project --format requirements-txt --output-file formable.txt --extra formable
uv export --frozen --no-dev --no-emit-project --format requirements-txt --output-file defdap.txt --extra defdap
uv export --frozen --no-dev --no-emit-project --format requirements-txt --output-file damask-3.1.0.txt --extra damask-3-1-0
uv export --frozen --no-dev --no-emit-project --format requirements-txt --output-file damask-3.0.0a7.txt --extra damask-a7
uv export --frozen --no-dev --no-emit-project --format requirements-txt --output-file damask-3.0.0a3.txt --extra damask-a3
```

To intentionally update dependencies, edit `pyproject.toml` and use `uv lock --upgrade`
before exporting and reviewing the changes. Keep `env_impl.yaml`'s Python version,
these files and the submitting application versions consistent. Platform markers
are retained; supported wheel targets must be checked when updating locks.

## Scientific Python environments

`formable_env` and `defdap_env` retain the names used by existing task schemas.
Their version specifiers identify the pinned library versions. Each uses a separate
installation and verifies the specific submodules used by its MatFlow task scripts,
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
networking, removes the container afterwards and sets `OMP_NUM_THREADS=1`. The
initial executable is serial/single-core. POSIX execution maps the invoking user's
UID/GID to avoid creating root-owned workflow outputs. The image must remain
available to the Docker daemon on each machine executing tasks; login-node checks
are not compute-node verification. Docker-blocked clusters need a site-supported
alternative implementation rather than assuming Docker is available.

References: [UV locking/export](https://docs.astral.sh/uv/concepts/projects/sync/),
[Docker digest pinning](https://docs.docker.com/reference/cli/docker/image/pull/#pull-an-image-by-digest-immutable-identifier).

## Editable development checkouts

The provisioning SDK branch adds explicit source overrides for development/CI:

```console
matflow env provision --name damask_parse_env --specifier version 3.1.0 --editable /path/to/matflow --editable /path/to/hpcflow
```

Repeat `--editable PATH` for each Python project, including dependencies such as
Formable. Distribution names are read from `pyproject.toml`, `setup.cfg`, or a
literal `setup(name="...")` in legacy `setup.py`, without running a build. `setup SITE` accepts the same option. Overrides affect selected UV
environments, not Docker images or imported definitions. Use `--dry-run`
to inspect source paths before installing, and `--replace` when switching an
already registered environment between ordinary and editable definitions.

The locked stack is installed first. The requested checkouts then replace the
published packages using editable installs with `--no-deps`. Runtime dependencies
are not resolved again; `uv pip check` must confirm compatibility. Build-system
dependencies may still be downloaded for the editable builds. Normal Python
verification and additional checks confirm the imported code comes from the
requested paths and matches the submitting application/SDK versions.

Editable installations use separate directories from ordinary locked installations.
Repeating provisioning refreshes editable metadata and verification. Source edits
are reflected without creating a new installation. Resolution records identify this
as mutable development mode and include source paths, Git revisions and dirty status
where available; they do not preserve the content of later edits or untracked files.

The existing `test_damask_input_files` regression accepts `--provision-damask`
and the editable source options directly through pytest. Its fixture provisions
both DAMASK environments, verifies reuse, and then runs the existing scientific
assertions. See the [test suite guide](../../../tests/README.md) for local and
GitHub Actions usage. The test runner must already have a provisioning-capable SDK
installed; the separate MTEX dependency/setup steps still apply.

Provisioning records are saved with each environment definition. Each submission
embeds its selected environments and those records; `environment.provisioning`
contains the recipe/lock and installation details. Its `submission` section captures
fresh Git revisions and dirty status for editable sources. It preserves the
provisioning-time details separately, but does not archive source files or patches.
