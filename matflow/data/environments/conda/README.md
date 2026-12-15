# MatFlow conda locks

These explicit conda-forge locks were resolved using micromamba 2.10.0-0.
The Python locks contain CPython 3.13.18 or 3.12.12, its native runtime
dependencies and pip. The catalogue combines them with the existing hashed
`uv/` requirements exports, which the environment's pip installs together
with the submitting MatFlow/HPCFlow wheels; UV itself is not used. UV remains
the default provisioning method.

Where a conda lock installs a Python distribution that a paired export also
pins (currently `packaging` in the Python 3.12 locks), the generator adds the
export's version as an exact conda spec. It fails if exports sharing a conda
lock pin that distribution differently. Non-Python conda packages with the same
name, such as the IANA `tzdata` data package, are not compared. HPCFlow repeats
the comparison against installed metadata before running pip.

The DAMASK Grid locks provide native solvers 3.1.0 and 3.0.0a7 on Linux
x86-64 and macOS Apple Silicon. Conda-forge has no corresponding 3.0.0a3
solver build. Docker remains the default solver. Select a native solver with:

```console
matflow env provision damask --specifier version 3.1.0 --method micromamba
```

The Julia 1.13.4 lock is only for Linux x86-64, the only platform conda-forge
builds Julia for. It contains no Python; MatFlow uses the official
SHA-256-pinned Julia archives on Windows and macOS instead. Julia packages are
locked separately by [`../julia/Manifest.toml`](../julia/Manifest.toml).

Locks use conda's explicit MD5 fragments: micromamba checks these during
installation, but MD5 is not collision-resistant. The separately downloaded
micromamba binary is SHA-256 verified. Lock resolution targets glibc 2.28
on Linux and macOS 11.0 on Apple Silicon; validate the target machines as well
as the submitting host. Solver startup checks do not prove scientific or
batch-node compatibility. The macOS wheel availability checks and cross-platform
solves do not replace actual macOS or Linux execution tests.

[`sources.yaml`](sources.yaml) is the lock source, as `pyproject.toml` is for
the `uv/` exports. Each entry lists its target platforms and a conda
`environment.yml`-style `environment` (`channels` and `dependencies`); Python
packages belong in the paired requirements export rather than `pip:` entries.
A lock pins Python with one exact `python=X.Y.Z` spec, or omits it entirely
when no Python requirements are paired with it.
Shared `overrides` set the oldest targeted glibc and macOS versions. Each
platform produces `NAME-PLATFORM.lock`; add new locks there, not in the script.

To refresh all locks from conda-forge metadata:

```console
python tools/update_conda_locks.py --micromamba /path/to/micromamba
```

This performs new solves, so dependency builds may change even if the top-level
versions do not. Review every diff and validate affected environments before
committing. Existing locks are consumed without solving during provisioning.
