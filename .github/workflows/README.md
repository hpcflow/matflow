These GitHub actions workflows are generated from Jinja templates from https://github.com/hpcflow-new/python-release-workflow.

The `generate_workflows.py` file is invoked like this to generate all of the workflow YAML file:

```yaml
cd .github/workflows
python generate_workflows.py . vars.jsonc
```

`doc-build.yml.in` and its generated caller use the shared
`github-support` documentation workflow, as do release builds. The standalone
workflow keeps its push trigger and prepares a temporary app-data/program cache;
the shared workflow deletes it after the build, including on failure. Releases
reuse their existing cache and delete it after all executable and docs consumers
finish. Merge the shared implementation before deploying these callers.

## Demo and MTEX tests

`test-demos.yml` is maintained directly. Its `cache-app-data` job prepares data
and programs with `matflow manage cache-all`, which downloads GitHub repository
archives instead of making a request for each file. The test job installs the
prepared artifact before running demos and Python MTEX integration tests.

The Python MTEX checks install `mtex[plot,io]` into the test environment; with
`--configure-python-env`, the test configuration then registers that interpreter
as `mtex_env` as well as `python_env`. The MATLAB
regressions require a real MATLAB/MTEX installation and a `matlab_env` providing
`run_mtex`; they skip when that environment is absent. To run those locally:

```console
matflow test --file test_sample_texture_mtex_python.py --file test_plot_orientations_mtex.py --integration --configure-python-env --with-env-source matlab-env.yaml -k matlab
```

The sampling test module also needs Python MTEX to check the MATLAB output.
A configured but invalid MATLAB environment is treated as an error.

## Release trigger

Releases use pushes to protected `develop` and `main`. The shared workflow checks
the exact commit's merged PR, preserves `[skip release]`, and builds from a fixed
release commit. Direct and generated bot pushes do not release.

## Recovering an unpublished stable release

The manually maintained `release-recovery.yml.in` template and its generated
`release-recovery.yml` caller use the shared release workflow's existing-tag mode.

In GitHub Actions, select **Recover stable release**, select the **main** branch,
and enter the existing release tag and previous stable tag. For the interrupted
0.4.0 release these are `v0.4.0` and `v0.3.0`. Review the tags and check
**confirm-publication** only when ready to publish to GitHub, PyPI, and the
documentation website. Dispatching without confirmation or from another branch
fails explicitly. This workflow shares the normal release concurrency group.

Recovery checks that the version has not been published, rebuilds from the
existing release commit, and skips version/tag changes and pushes to the MatFlow
repository. It still publishes packages, binaries, and the documentation website.
Do not use it for a version already published to either GitHub or PyPI; that
requires inspecting and completing the remaining publication steps separately.

## Release provisioning gate

The normal and recovery release callers and their templates request the shared release workflow's
optional `provisioning_validation` hook. It tests the just-built MatFlow wheel and
the installed, published HPCFlow version through `test_damask_input_files`, before
GitHub or PyPI publication. Candidate packages are installed without re-resolving
scientific dependencies. Their exact wheel hashes are recorded in provisioning
and embedded in the workflow submission. The shared hook must be deployed before
this caller is merged.

Demo CI and both release hooks provision DAMASK and its parser with the public
`matflow env provision` CLI in an isolated configuration, then supply the
registered environment file to the demo test via `--with-env-source`. Demo CI
builds an HPCFlow wheel from source when the locked HPCFlow dependency is a Git
commit or an explicit HPCFlow ref is selected; otherwise provisioning fetches
the published HPCFlow release from PyPI. Managed installations stay outside
the uploaded pytest directories.

Recovery runs the provisioning check for tags containing the environments catalogue;
historical tags without provisioning support skip that check. Existing confirmation
and unpublished-version checks still apply.
