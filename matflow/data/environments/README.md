# Built-in environments

`catalogue.yaml` defines environment roles, version selectors and available
implementations. Catalogue entries use unsuffixed names; legacy names ending in
`_env` still work in task schemas and provisioning requests. The `uv/` directory
contains Python dependency locks. The `conda/` directory contains explicit
micromamba locks for those Python environments, selected DAMASK solvers and
Julia; see [conda/README.md](conda/README.md).

DAMASK solver versions 3.1.0, 3.0.0-alpha7 and 3.0.0-alpha3 offer Docker,
Apptainer and Singularity implementations using the same pinned OCI source.
Docker remains the default. On a Linux cluster, select explicitly:

```console
matflow env provision damask --specifier version 3.1.0 --method apptainer
```

Use `--method singularity` for sites providing that command. Both methods require
Bash, an installed engine supporting `--no-eval`, and a matching Linux host
architecture. Provisioning converts the source into a managed SIF, verifies its
readiness command and records its SHA-256. Jobs use the local SIF without pulls.
The image directory must be visible at the same path on compute nodes.

A site selection manifest can use `prefer: [apptainer]` (or `[singularity]`) and
`setup: ["module load apptainer"]` for `damask`. Use the actual module name
provided by the site. Module setup runs for provisioning, checks and jobs.
Choose a provisioning root on shared storage and configure temporary space and
engine caches through site setup when needed for large image conversions.

These initial DAMASK SIF definitions run the image runscript with one OpenMP
thread. Generic SDK provisioners also accept an explicit `command` list to use
`exec`, plus bind mounts, environment variables and engine runtime arguments.
They can be subclassed and registered by MatFlow if additional solver policy is
needed. MPI/multi-node launch policies are not configured by these definitions.

Windows/macOS cannot provision SIF environments directly. Provision on the
cluster. Submission checks run on the submission host, not on compute nodes.

### Existing SIF files

The `damask` entry's last variant provisions DAMASK from a SIF you already
have, replacing `matflow env setup damask --singularity-sif`:

```console
matflow env provision damask --method apptainer-sif --var sif_path damask.sif --specifier version 3.1.0
```

Provisioning copies the SIF into managed storage under `--root`, records its
SHA-256 and runs the image's runscript with `--help`. A relative `sif_path` is
resolved against the current directory. The variant accepts any `version`
specifier: when given, it is saved with the environment and must match the
version DAMASK reports. Without it, the environment has no version specifier and
the reported version is only recorded. Use `--method singularity-sif` on sites
providing `singularity` instead. `--var run_args "..."` passes additional engine
options, such as `--var run_args "--bind /scratch"`, to the provisioning check and
jobs. Add `--in-place` to use the SIF where it is instead of copying it; the
environment is then external, so the file is not checksummed and must stay at
that path. Without `--method apptainer-sif` or `--method singularity-sif`, the fixed
registry-image variants above are selected.

## Julia 1.13.4

The `julia` environment provides `julia` and `julia_script` executables
(for example `<<executable:julia>> script.jl`) with the packages locked in
[`julia/Manifest.toml`](julia/Manifest.toml), currently JSON3. Linux x86-64
uses the micromamba lock; Windows x86-64 and macOS Apple Silicon download the
official julialang.org archive, which is checked against its SHA-256. Either way,
provisioning copies the project into the installation, runs `Pkg.instantiate()`
and `Pkg.precompile()` into a depot inside it, then checks `using JSON3`.

```console
matflow env provision julia
matflow env repl -n julia
matflow env shell -n julia
```

The REPL and shell use the same project and depot as jobs (`JULIA_PROJECT` and
`JULIA_DEPOT_PATH`), not `~/.julia`, and both set `JULIA_PKG_OFFLINE=true`.
In the Julia REPL, try `using JSON3` and use `exit()` to return to your shell.
In the environment shell, run `julia`, try `using JSON3`, then type `exit` to
return to your original shell. Python environments support
`matflow env repl -n python` and `matflow env shell -n python`; bare `python`
uses the managed interpreter. If a previously provisioned environment lacks
the `repl` executable, repeat its original provisioning command with
`--replace`. Inspect the managed environment in the REPL, but change its package
list in the source project rather than installing packages into the managed copy.

To change the packages, edit the project with the same Julia version and an
empty temporary depot, then copy both `Project.toml` and `Manifest.toml` here:

```console
JULIA_DEPOT_PATH=/tmp/depot: julia --project=matflow/data/environments/julia -e 'using Pkg; Pkg.add("JSON3")'
```

Changing either file changes the installation fingerprint. The Manifest's
`julia_version` must match the environment's `version` specifier.

## Molly molecular dynamics

`molly` is a separate Julia 1.13.4 environment with [Molly.jl](https://juliamolsim.github.io/Molly.jl/stable/)
1.0.1 locked in [`molly/Manifest.toml`](molly/Manifest.toml). Provisioning
downloads and precompiles its dependencies and checks `using Molly`. Jobs
use that environment's local project and depot in offline mode.

```console
matflow env provision molly
matflow demo-workflow go molly_lennard_jones --wait
```

The single-threaded demo runs 100 velocity Verlet steps for eight particles in a
periodic Lennard-Jones system. It saves `molly_energy.csv` with step, time in
picoseconds, and total energy in kJ/mol. To explore the package interactively,
run `matflow env repl -n molly`, then `using Molly`. To update the lock, use
Julia 1.13.4 and a fresh depot as above, targeting the `molly/` project rather
than `julia/`.

## DREAM.3D 6.5.171

The final legacy release used by MatFlow's synthetic-generation tasks is
DREAM.3D 6.5.171. BlueQuartz now supplies it on request:
<https://dream3d.bluequartz.net/Download/>. The former public binary URLs return
404. DREAM3D-NX is a separate successor; do not substitute its executable for
PipelineRunner in these legacy task schemas.

The `dream_3D` role uses `Dream3DProvisioner`: a managed native distribution
plus a UV Python environment containing MatFlow/HPCFlow and the scientific/parser
lock. It provides both `dream_3D_runner` and `python_script`, as the existing
tasks require. Python currently reuses the tested DAMASK 3.1 parser lock, which
also installs the DAMASK Python library.

Import an extracted Windows installation:

```powershell
matflow env provision dream_3D --var dream3d_source 'C:\software\DREAM3D-6.5.171-Win64'
```

Local directories are hashed during planning and reused in place; they must remain
available and unchanged. Archives are extracted into managed storage. An archive containing a top-level
folder also needs `--var dream3d_subdir DREAM3D-6.5.171-Win64`. For a vendor HTTPS
link, provide `--var dream3d_source URL` and `--var dream3d_sha256 SHA256` using a
known checksum for that archive. Downloads are streamed, hash-checked, cached and
then extracted; no URL or checksum is guessed or fetched from a floating release.
ZIP and TAR distributions are supported. TAR extraction requires Python with the
standard-library data extraction filter (current patched releases provide it).

Defaults locate `PipelineRunner.exe` on Windows and `bin/PipelineRunner` on Linux.
A custom catalogue can override `runner_path` for another layout. Only Windows
x86-64 and Linux x86-64 are selected by the built-in entry. Linux execution still
needs validation with a vendor Linux archive and suitable system libraries.

Checks verify the managed distribution and Python environment, then execute an
empty pipeline with `--pipeline`. They do not use help/version flags because this
Windows build displays those through a modal dialog when launched by PowerShell.
Qt is configured for headless use. This startup check is separate from scientific
workflow validation. The native runner reports the SIMPL runtime version, which
is different from the DREAM.3D bundle version.

Repeat provisioning reuses the installation. Checks of extracted archives do not
need the source archive; checks of existing directories verify the original
installation. Local-source planning still needs the original to pin a new plan.
The supplied Windows installation is roughly 815 MiB and is not duplicated. Use a persistent,
shared `--root` on a cluster. Editable application/SDK options work as for other
UV environments.

The built-in Windows definition sets `windows_compatibility: WIN8RTM` (Windows 8),
matching the working setting on the supplied installation. A small Python launcher
passes `__COMPAT_LAYER` only to PipelineRunner's process; it does not modify the
registry, the Python environment or subsequent jobs. Set the option to `null` in
a custom catalogue to disable it. The option is ignored on Linux. Without it,
this Windows installation showed native heap-corruption exits on a relocated copy
even though an empty pipeline completed. Scientific workflow validation is
therefore necessary in addition to startup checks.

Development validation used an isolated configuration, local MatFlow/HPCFlow
editables and the supplied Windows installation. Provisioning, repeated reuse,
submission checks, native pipeline execution and the default generation/parser
actions passed. The existing two-task orientation regression still fails when
HPCFlow replaces a parameter-array ZIP on its second task (Windows file-lock
error); this is separate from native provisioning. Linux remains unvalidated.
