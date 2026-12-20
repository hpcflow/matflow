
<a name="v0.6.0a12"></a>
## [v0.6.0a12](https://github.com/hpcflow/matflow/compare/v0.6.0a11...v0.6.0a12) - 2026.12.20

### ✨ Features

* use Ni parameters in the RVE_extrusion_EBSD demo

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.6.0a11"></a>
## [v0.6.0a11](https://github.com/hpcflow/matflow/compare/v0.6.0a10...v0.6.0a11) - 2026.12.09

### 🐛 Bug Fixes

* port load_microstructure_EBSD to the DefDAP 1.x API

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.6.0a10"></a>
## [v0.6.0a10](https://github.com/hpcflow/matflow/compare/v0.6.0a9...v0.6.0a10) - 2026.12.09

### 🐛 Bug Fixes

* load RVE_extrusion_EBSD demo in plane strain


<a name="v0.6.0a9"></a>
## [v0.6.0a9](https://github.com/hpcflow/matflow/compare/v0.6.0a8...v0.6.0a9) - 2026.12.09

### ✨ Features

* add a bundled first-run elasticity demo
* add initial scripts for OpenFOAM CP input files

### 🐛 Bug Fixes

* bundle Rich Unicode tables in PyInstaller builds
* include demo support scripts in frozen MatFlow builds

### 👷 Build changes

* require PyInstaller 6.22.3 or later
* bump PyInstaller to 6.22.3


<a name="v0.6.0a8"></a>
## [v0.6.0a8](https://github.com/hpcflow/matflow/compare/v0.6.0a7...v0.6.0a8) - 2026.12.09

### ✨ Features

* bump hpcflow version to 0.5.0


<a name="v0.6.0a7"></a>
## [v0.6.0a7](https://github.com/hpcflow/matflow/compare/v0.6.0a6...v0.6.0a7) - 2026.12.07

### ✨ Features

* bump hpcflow version to 0.5.0a3

### 🐛 Bug Fixes

* trigger releases from accepted branch pushes

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.6.0a6"></a>
## [v0.6.0a6](https://github.com/hpcflow/matflow/compare/v0.6.0a5...v0.6.0a6) - 2026.12.02

### ✨ Features

* update CP fitting analysis notebook
* add convergence check and best parameters to LM fitting
* test foramble PR [#18](https://github.com/hpcflow/matflow/issues/18) to support bounded CP parameter fitting

### 🐛 Bug Fixes

* apply specified perturbations correctly and use consistent clipping/reversal at bounds

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.6.0a5"></a>
## [v0.6.0a5](https://github.com/hpcflow/matflow/compare/v0.6.0a4...v0.6.0a5) - 2026.11.24

### ✨ Features

* bump hpcflow version to 0.5.0a2

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.6.0a4"></a>
## [v0.6.0a4](https://github.com/hpcflow/matflow/compare/v0.6.0a3...v0.6.0a4) - 2026.11.23

### ✨ Features

* add richer representation of SuS results for non-matflow implementation

### 🐛 Bug Fixes

* missing utils module

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.6.0a3"></a>
## [v0.6.0a3](https://github.com/hpcflow/matflow/compare/v0.6.0a2...v0.6.0a3) - 2026.11.23

### ✨ Features

* bump hpcflow version to 0.5.0a1

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.6.0a2"></a>
## [v0.6.0a2](https://github.com/hpcflow/matflow/compare/v0.6.0a1...v0.6.0a2) - 2026.11.23

### ✨ Features

* add MTEX orientation plotting options

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.6.0a1"></a>
## [v0.6.0a1](https://github.com/hpcflow/matflow/compare/v0.6.0a0...v0.6.0a1) - 2026.11.20

### 🐛 Bug Fixes

* tweaks to ROM-training data generation workflow

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.6.0a0"></a>
## [v0.6.0a0](https://github.com/hpcflow/matflow/compare/v0.5.0...v0.6.0a0) - 2026.11.19

### ✨ Features

* bump hpcflow version to 0.5.0a0
* set matflow-configs as the remote import directory

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.5.0"></a>
## [v0.5.0](https://github.com/hpcflow/matflow/compare/v0.5.0a10...v0.5.0) - 2026.11.19

### ✨ Features

* bump hpcflow version to 0.4.0

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.5.0a10"></a>
## [v0.5.0a10](https://github.com/hpcflow/matflow/compare/v0.5.0a9...v0.5.0a10) - 2026.11.19

### ✨ Features

* bump hpcflow version to 0.4.0a21

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.5.0a9"></a>
## [v0.5.0a9](https://github.com/hpcflow/matflow/compare/v0.5.0a8...v0.5.0a9) - 2026.11.19

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.5.0a8"></a>
## [v0.5.0a8](https://github.com/hpcflow/matflow/compare/v0.5.0a7...v0.5.0a8) - 2026.11.11

### ✨ Features

* bump hpcflow version to 0.4.0a17
* use provided orientations directly rather than via a ODF in Dream3D VE generation
* print progress in sampling multiple orientation sets from EBSD

### 🐛 Bug Fixes

* tests and docs for sample_texture_EBSD.py
* use repeats in orientation sampling of ROM-training data workflow
* tweaks to ROM-training data generation workflow

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.5.0a7"></a>
## [v0.5.0a7](https://github.com/hpcflow/matflow/compare/v0.5.0a6...v0.5.0a7) - 2026.11.10

### 🐛 Bug Fixes

* use `np.power` instead of numpy v2 `np.pow`

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.5.0a6"></a>
## [v0.5.0a6](https://github.com/hpcflow/matflow/compare/v0.5.0a5...v0.5.0a6) - 2026.11.06

### ✨ Features

* bump hpcflow version to 0.4.0a15
* **mtex:** add explicit EBSD corrections and MTEX 7 compatibility

### 🐛 Bug Fixes

* down-cast VE `element_material_idx` from int64 to int32
* **ci:** clean demo cache and limit pytest artifact retention
* **ci:** cache demo assets and gate MATLAB regressions

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.5.0a5"></a>
## [v0.5.0a5](https://github.com/hpcflow/matflow/compare/v0.5.0a4...v0.5.0a5) - 2026.10.29

### 🐛 Bug Fixes

* broken imports
* generate_volume_element_from_voronoi task when seeds/orientations are read from files

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.5.0a4"></a>
## [v0.5.0a4](https://github.com/hpcflow/matflow/compare/v0.5.0a3...v0.5.0a4) - 2026.10.29

### ✨ Features

* support optimalSample sampling methods in MTEX EBSD texture sampling
* add random_exponential load case
* bump hpcflow version to 0.4.0a8
* bump hpcflow version to 0.4.0a7
* add test task schema for generating multiple load cases to be used with new SchemaOutput.multiplicity arg

### 🐛 Bug Fixes

* tests
* use resource_value random seed by default in random_exponential load case
* load case test
* use demo-data for posterior.txt
* update training workflow
* tweaks
* TODOs in generate_ROM_training_data.yaml
* tweaks

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.5.0a3"></a>
## [v0.5.0a3](https://github.com/hpcflow/matflow/compare/v0.5.0a2...v0.5.0a3) - 2026.10.29

### ✨ Features

* bump hpcflow version to 0.4.0a9

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.5.0a2"></a>
## [v0.5.0a2](https://github.com/hpcflow/matflow/compare/v0.5.0a1...v0.5.0a2) - 2026.10.27

### ✨ Features

* bump hpcflow version to 0.4.0a6

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.5.0a1"></a>
## [v0.5.0a1](https://github.com/hpcflow/matflow/compare/v0.5.0a0...v0.5.0a1) - 2026.10.27

### ✨ Features

* bump hpcflow version to 0.4.0a5

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.5.0a0"></a>
## [v0.5.0a0](https://github.com/hpcflow/matflow/compare/v0.4.0...v0.5.0a0) - 2026.10.22

### ✨ Features

* bump hpcflow version to 0.4.0a0

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.4.0"></a>
## [v0.4.0](https://github.com/hpcflow/matflow/compare/v0.4.0a18...v0.4.0) - 2026.10.21


<a name="v0.4.0a18"></a>
## [v0.4.0a18](https://github.com/hpcflow/matflow/compare/v0.4.0a17...v0.4.0a18) - 2026.10.21

### ✨ Features

* bump hpcflow version to 0.3.0

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.4.0a17"></a>
## [v0.4.0a17](https://github.com/hpcflow/matflow/compare/v0.4.0a16...v0.4.0a17) - 2026.10.21

### ✨ Features

* bump hpcflow version to 0.3.0a20

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.4.0a16"></a>
## [v0.4.0a16](https://github.com/hpcflow/matflow/compare/v0.4.0a15...v0.4.0a16) - 2026.10.21

### ✨ Features

* bump hpcflow version to 0.3.0a19

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.4.0a15"></a>
## [v0.4.0a15](https://github.com/hpcflow/matflow/compare/v0.4.0a14...v0.4.0a15) - 2026.10.20

### ♻ Code Refactoring

* do not store damask_stdout_file by default

### ✨ Features

* bump hpcflow version to 0.3.0a18

### 🐛 Bug Fixes

* fix mtex tasks that assume orientations are stored in Zarr groups

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.4.0a14"></a>
## [v0.4.0a14](https://github.com/hpcflow/matflow/compare/v0.4.0a13...v0.4.0a14) - 2026.10.20

### ✨ Features

* add `random_polynomial` load case method

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.4.0a13"></a>
## [v0.4.0a13](https://github.com/hpcflow/matflow/compare/v0.4.0a12...v0.4.0a13) - 2026.10.19

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.4.0a12"></a>
## [v0.4.0a12](https://github.com/hpcflow/matflow/compare/v0.4.0a11...v0.4.0a12) - 2026.10.19

### ♻ Code Refactoring

* migrate task schemas to task-schema-level `save_files`

### ✨ Features

* bump hpcflow version to 0.3.0a15

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.4.0a11"></a>
## [v0.4.0a11](https://github.com/hpcflow/matflow/compare/v0.4.0a10...v0.4.0a11) - 2026.09.24

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.4.0a10"></a>
## [v0.4.0a10](https://github.com/hpcflow/matflow/compare/v0.4.0a9...v0.4.0a10) - 2026.09.15

### 🐛 Bug Fixes

* tests


<a name="v0.4.0a9"></a>
## [v0.4.0a9](https://github.com/hpcflow/matflow/compare/v0.4.0a8...v0.4.0a9) - 2026.09.15

### ♻ Code Refactoring

* encapsulate some behaviour in subset simulation related objects
* define a `SubsetSimulationResult` object
* remove initial attempts at SuS-DA

### ✨ Features

* return mean MMH component acceptance rate and mean jump distance

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.4.0a8"></a>
## [v0.4.0a8](https://github.com/hpcflow/matflow/compare/v0.4.0a7...v0.4.0a8) - 2026.09.14

### ✨ Features

* bump hpcflow version
* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.4.0a7"></a>
## [v0.4.0a7](https://github.com/hpcflow/matflow/compare/v0.4.0a6...v0.4.0a7) - 2026.09.11

### ✨ Features

* add printed summary to collate results
* initial delayed acceptance SuS DAMASK demo

### 🐛 Bug Fixes

* tests
* SuS collate_results vanilla
* improve numerical stability in SuS-DA, and note that temperature should have an appropriate scale
* handle simulation failures in the coarse subchain in SuS-DA
* num dimensions in DA SuS DAMASK demo
* various improvements and implementation of a more-correct delayed-acceptance SuS variant
* add multi-level delayed acceptance toy model subset simulation workflow

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.4.0a6"></a>
## [v0.4.0a6](https://github.com/hpcflow/matflow/compare/v0.4.0a5...v0.4.0a6) - 2026.09.10

### ✨ Features

* bump hpcflow version
* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.4.0a5"></a>
## [v0.4.0a5](https://github.com/hpcflow/matflow/compare/v0.4.0a4...v0.4.0a5) - 2026.08.21

### 🐛 Bug Fixes

* increase number of load incs in Mg DAMASK example

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.4.0a4"></a>
## [v0.4.0a4](https://github.com/hpcflow/matflow/compare/v0.4.0a3...v0.4.0a4) - 2026.08.21

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.4.0a3"></a>
## [v0.4.0a3](https://github.com/hpcflow/matflow/compare/v0.4.0a2...v0.4.0a3) - 2026.08.04

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.4.0a2"></a>
## [v0.4.0a2](https://github.com/hpcflow/matflow/compare/v0.4.0a1...v0.4.0a2) - 2026.07.30

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.4.0a1"></a>
## [v0.4.0a1](https://github.com/hpcflow/matflow/compare/v0.4.0a0...v0.4.0a1) - 2026.06.17

### ✨ Features

* Add task for defining DIC region with cropped edges
* Add task for running DIC with pyvale

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.4.0a0"></a>
## [v0.4.0a0](https://github.com/hpcflow/matflow/compare/v0.3.1a1...v0.4.0a0) - 2026.06.15

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.1a1"></a>
## [v0.3.1a1](https://github.com/hpcflow/matflow/compare/v0.3.1a0...v0.3.1a1) - 2026.06.15

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.1a0"></a>
## [v0.3.1a0](https://github.com/hpcflow/matflow/compare/v0.3.0...v0.3.1a0) - 2026.06.15

### 👷 Build changes

* set PATCH level bumps for other commit types including build
* update binary download links file [skip ci]


<a name="v0.3.0"></a>
## [v0.3.0](https://github.com/hpcflow/matflow/compare/v0.3.0a248...v0.3.0) - 2026.05.05

### ✨ Features

* test-pre-python workflow to allow dispatch from dev branch

### 🐛 Bug Fixes

* docs link in README

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a248"></a>
## [v0.3.0a248](https://github.com/hpcflow/matflow/compare/v0.3.0a247...v0.3.0a248) - 2026.05.05

### ✨ Features

* bump hpcflow version
* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a247"></a>
## [v0.3.0a247](https://github.com/hpcflow/matflow/compare/v0.3.0a246...v0.3.0a247) - 2026.05.04

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a246"></a>
## [v0.3.0a246](https://github.com/hpcflow/matflow/compare/v0.3.0a245...v0.3.0a246) - 2026.04.27

### 🐛 Bug Fixes

* import error


<a name="v0.3.0a245"></a>
## [v0.3.0a245](https://github.com/hpcflow/matflow/compare/v0.3.0a244...v0.3.0a245) - 2026.04.21

### ♻ Code Refactoring

* toy model sus

### ✨ Features

* record SuS acceptance rate for each level
* support arbitrary proposal distributions in `generate_next_state`
* bump hpcflow version
* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a244"></a>
## [v0.3.0a244](https://github.com/hpcflow/matflow/compare/v0.3.0a243...v0.3.0a244) - 2026.04.13

### 👷 Build changes

* sync updates from docs repo
* sync updates from CI and docs repos
* update binary download links file [skip ci]


<a name="v0.3.0a243"></a>
## [v0.3.0a243](https://github.com/hpcflow/matflow/compare/v0.3.0a242...v0.3.0a243) - 2026.04.10

### 🐛 Bug Fixes

* add random seed to toy model subset simulation demo
* tweaks to subset simulation to make reproducible via random seed

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a242"></a>
## [v0.3.0a242](https://github.com/hpcflow/matflow/compare/v0.3.0a241...v0.3.0a242) - 2026.04.10

### ✨ Features

* support random seed in `seeds_from_random`

### 🐛 Bug Fixes

* variables in test-demos for PR-triggered run
* docker run command in damask env setup
* pass permissions to damask docker image command in test-demos
* missing pip dep
* test-demos
* test-demos
* disable DAMASKs parallel VTK writing on Windows
* respect config overrides in `isolated_app_config` fixture

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a241"></a>
## [v0.3.0a241](https://github.com/hpcflow/matflow/compare/v0.3.0a240...v0.3.0a241) - 2026.04.10

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a240"></a>
## [v0.3.0a240](https://github.com/hpcflow/matflow/compare/v0.3.0a239...v0.3.0a240) - 2026.04.09

### 🐛 Bug Fixes

* script `modify_VE_spread_orientations` so Zarr arrays are cast to numpy

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a239"></a>
## [v0.3.0a239](https://github.com/hpcflow/matflow/compare/v0.3.0a238...v0.3.0a239) - 2026.04.09

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a238"></a>
## [v0.3.0a238](https://github.com/hpcflow/matflow/compare/v0.3.0a237...v0.3.0a238) - 2026.04.05

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a237"></a>
## [v0.3.0a237](https://github.com/hpcflow/matflow/compare/v0.3.0a236...v0.3.0a237) - 2026.03.26

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a236"></a>
## [v0.3.0a236](https://github.com/hpcflow/matflow/compare/v0.3.0a235...v0.3.0a236) - 2026.03.26

### ✨ Features

* bump hpcflow version

### 🐛 Bug Fixes

* **subset-sim:** update toy model prop std to 1.0; works much better

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a235"></a>
## [v0.3.0a235](https://github.com/hpcflow/matflow/compare/v0.3.0a234...v0.3.0a235) - 2026.03.25

### 🐛 Bug Fixes

* estimation of CoV in subset sim collate_results
* **subset-sim:** missing modifications to `collate_results` task schema
* **subset-sim:** maintain structure of g for indicator functon

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a234"></a>
## [v0.3.0a234](https://github.com/hpcflow/matflow/compare/v0.3.0a233...v0.3.0a234) - 2026.03.23

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a233"></a>
## [v0.3.0a233](https://github.com/hpcflow/matflow/compare/v0.3.0a232...v0.3.0a233) - 2026.03.23

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a232"></a>
## [v0.3.0a232](https://github.com/hpcflow/matflow/compare/v0.3.0a231...v0.3.0a232) - 2026.03.20

### ✨ Features

* set matlab RNG in MTEX scripts

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a231"></a>
## [v0.3.0a231](https://github.com/hpcflow/matflow/compare/v0.3.0a230...v0.3.0a231) - 2026.03.20

### ✨ Features

* bump hpcflow version
* bump hpcflow version
* bump hpcflow version
* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a230"></a>
## [v0.3.0a230](https://github.com/hpcflow/matflow/compare/v0.3.0a229...v0.3.0a230) - 2026.03.19

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a229"></a>
## [v0.3.0a229](https://github.com/hpcflow/matflow/compare/v0.3.0a228...v0.3.0a229) - 2026.03.19

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a228"></a>
## [v0.3.0a228](https://github.com/hpcflow/matflow/compare/v0.3.0a227...v0.3.0a228) - 2026.03.05

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a227"></a>
## [v0.3.0a227](https://github.com/hpcflow/matflow/compare/v0.3.0a226...v0.3.0a227) - 2026.03.02

### ✨ Features

* bump hpcflow version
* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a226"></a>
## [v0.3.0a226](https://github.com/hpcflow/matflow/compare/v0.3.0a225...v0.3.0a226) - 2026.01.20

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a225"></a>
## [v0.3.0a225](https://github.com/hpcflow/matflow/compare/v0.3.0a224...v0.3.0a225) - 2026.01.20

### 🐛 Bug Fixes

* add missing groups in subset sim workflows

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a224"></a>
## [v0.3.0a224](https://github.com/hpcflow/matflow/compare/v0.3.0a223...v0.3.0a224) - 2026.01.15

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a223"></a>
## [v0.3.0a223](https://github.com/hpcflow/matflow/compare/v0.3.0a222...v0.3.0a223) - 2026.01.15

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a222"></a>
## [v0.3.0a222](https://github.com/hpcflow/matflow/compare/v0.3.0a221...v0.3.0a222) - 2026.01.13

### ✨ Features

* initial support for CIPHER simulations
* initial support for CIPHER simulations

### 🐛 Bug Fixes

* demo of how to implement `from_statistics_dual_phase_orientations`

### 👷 Build changes

* update binary download links file [skip ci]
* merge


<a name="v0.3.0a221"></a>
## [v0.3.0a221](https://github.com/hpcflow/matflow/compare/v0.3.0a220...v0.3.0a221) - 2026.01.10

### 🐛 Bug Fixes

* remove duplicate method `LoadStep.random_inc` (my fault!)

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a220"></a>
## [v0.3.0a220](https://github.com/hpcflow/matflow/compare/v0.3.0a219...v0.3.0a220) - 2026.01.10

### ✨ Features

* bump hpcflow version


<a name="v0.3.0a219"></a>
## [v0.3.0a219](https://github.com/hpcflow/matflow/compare/v0.3.0a218...v0.3.0a219) - 2026.01.10

### ♻ Code Refactoring

* move `env_configure_python` to hpcflow

### ✨ Features

* bump hpcflow version
* bump hpcflow version

### 🐛 Bug Fixes

* add missing hidden import
* cli tests
* tests
* remove deprecated py3.9 support

### 👷 Build changes

* update GH action workflows to reflect recent upstream changes


<a name="v0.3.0a218"></a>
## [v0.3.0a218](https://github.com/hpcflow/matflow/compare/v0.3.0a217...v0.3.0a218) - 2025.12.11


<a name="v0.3.0a217"></a>
## [v0.3.0a217](https://github.com/hpcflow/matflow/compare/v0.3.0a216...v0.3.0a217) - 2025.12.08

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a216"></a>
## [v0.3.0a216](https://github.com/hpcflow/matflow/compare/v0.3.0a215...v0.3.0a216) - 2025.12.02

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a215"></a>
## [v0.3.0a215](https://github.com/hpcflow/matflow/compare/v0.3.0a214...v0.3.0a215) - 2025.11.26

### 🐛 Bug Fixes

* some env fix
* some env fix

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a214"></a>
## [v0.3.0a214](https://github.com/hpcflow/matflow/compare/v0.3.0a213...v0.3.0a214) - 2025.11.25

### ♻ Code Refactoring

* remove unused imports

### ✨ Features

* bump hpcflow version
* bump hpcflow version
* updates to moose schemas
* add `MooseInputDeck` parameter value class
* add damask_from_input_files demo to compare with moose_from_files
* add moose input file demo

### 🐛 Bug Fixes

* updates to env setup
* various updates
* small changes to moose stuff
* assume scalar data in `parse_exodus` if shape not in lookup
* rename basic moose workflow
* basic moose workflow

### 👷 Build changes

* merge branch 'develop' into workshop-prep
* update binary download links file [skip ci]


<a name="v0.3.0a213"></a>
## [v0.3.0a213](https://github.com/hpcflow/matflow/compare/v0.3.0a212...v0.3.0a213) - 2025.11.21

### ✨ Features

* bump hpcflow version

### 🐛 Bug Fixes

* set executable bit on additional files for mtex programs

### 👷 Build changes

* merge branch 'develop' into fix/macos-mtex
* update binary download links file [skip ci]


<a name="v0.3.0a212"></a>
## [v0.3.0a212](https://github.com/hpcflow/matflow/compare/v0.3.0a211...v0.3.0a212) - 2025.11.21

### ✨ Features

* add env setup damask
* bump hpcflow version

### 👷 Build changes

* merge branch 'env/docker' into bump/hpcflow
* update binary download links file [skip ci]


<a name="v0.3.0a211"></a>
## [v0.3.0a211](https://github.com/hpcflow/matflow/compare/v0.3.0a210...v0.3.0a211) - 2025.11.21

### ✨ Features

* implement mesh refinement and inverse optimisation MOOSE workflows
* add plate geometry moose workflow
* use template in gmsh mesh generation workflow
* add some parametrisation to plate-with-hole
* some initial basic gmsh integration
* Add MOOSE simualtions

### 🐛 Bug Fixes

* remove commented-out
* tidy up lm_fit_moose
* moose mesh refine workflow
* schemas
* update gmsh workflow
* task parametrisation
* IFG inputs and format escpaing

### 👷 Build changes

* merge in develop
* update binary download links file [skip ci]
* merge branch 'develop' into software/moose
* merge branch 'develop' into software/moose
* merge
* merge branch 'software/gmsh' into software/moose
* merge in develop


<a name="v0.3.0a210"></a>
## [v0.3.0a210](https://github.com/hpcflow/matflow/compare/v0.3.0a209...v0.3.0a210) - 2025.11.21

### ✨ Features

* add macos MTEX programs
* update data manifest for linux mtex programs
* bump hpcflow version
* add `matflow env setup` for various envs

### 👷 Build changes

* merge branch 'bump/hpcflow' into feat/configure-env


<a name="v0.3.0a209"></a>
## [v0.3.0a209](https://github.com/hpcflow/matflow/compare/v0.3.0a208...v0.3.0a209) - 2025.11.20

### ✨ Features

* bump hpcflow version
* bump hpcflow version

### 🐛 Bug Fixes

* set both the shell script and the binary to executable for linux MTEX program

### 👷 Build changes

* merge branch 'bump/hpcflow' into feat/set-executable
* update binary download links file [skip ci]


<a name="v0.3.0a208"></a>
## [v0.3.0a208](https://github.com/hpcflow/matflow/compare/v0.3.0a207...v0.3.0a208) - 2025.11.18

### 🐛 Bug Fixes

* manifest for sample_texture_CTF linux program

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a207"></a>
## [v0.3.0a207](https://github.com/hpcflow/matflow/compare/v0.3.0a206...v0.3.0a207) - 2025.11.18

### ✨ Features

* bump hpcflow version
* add first linux MTEX program

### 👷 Build changes

* merge branch 'bump/hpcflow' into feat/program-extra-files
* update binary download links file [skip ci]


<a name="v0.3.0a206"></a>
## [v0.3.0a206](https://github.com/hpcflow/matflow/compare/v0.3.0a205...v0.3.0a206) - 2025.11.17

### 🐛 Bug Fixes

* pyinstaller hook


<a name="v0.3.0a205"></a>
## [v0.3.0a205](https://github.com/hpcflow/matflow/compare/v0.3.0a204...v0.3.0a205) - 2025.11.17

### ✨ Features

* update sample_texture_model_ODF
* update MTEX tasks to include precompiled execution mode
* bump hpcflow version
* move data/programs to a separate repo
* add a demo workflow for demostrating different MTEX script exec modes
* option to run `sample_texture_CTF` from a precompiled program

### 🐛 Bug Fixes

* remove outstanding `compile:` keys for MTEX task demo workflows
* update MTEX demo workflows
* add missing __init__.py

### 👷 Build changes

* merge branch 'bump/hpcflow' into feat/programs
* merge branch 'develop' into feat/programs
* update binary download links file [skip ci]
* merge branch 'develop' into feat/programs


<a name="v0.3.0a204"></a>
## [v0.3.0a204](https://github.com/hpcflow/matflow/compare/v0.3.0a203...v0.3.0a204) - 2025.11.15

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a203"></a>
## [v0.3.0a203](https://github.com/hpcflow/matflow/compare/v0.3.0a202...v0.3.0a203) - 2025.11.15

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* merge in develop
* update binary download links file [skip ci]


<a name="v0.3.0a202"></a>
## [v0.3.0a202](https://github.com/hpcflow/matflow/compare/v0.3.0a201...v0.3.0a202) - 2025.11.15

### 🐛 Bug Fixes

* update default config dir to `~/.matflow`

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a201"></a>
## [v0.3.0a201](https://github.com/hpcflow/matflow/compare/v0.3.0a200...v0.3.0a201) - 2025.11.15

### ♻ Code Refactoring

* rename matflow-new to matflow

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a200"></a>
## [v0.3.0a200](https://github.com/hpcflow/matflow/compare/v0.3.0a199...v0.3.0a200) - 2025.11.14

### ✨ Features

* bump hpcflow version

### 🐛 Bug Fixes

* visualise_VE

### 👷 Build changes

* merge branch 'bump/hpcflow' into fix/visualise_VE
* update binary download links file [skip ci]


<a name="v0.3.0a199"></a>
## [v0.3.0a199](https://github.com/hpcflow/matflow/compare/v0.3.0a198...v0.3.0a199) - 2025.11.14

### ✨ Features

* bump hpcflow version

### 🐛 Bug Fixes

* typing in py3.9
* tidying up the `Surrogate` class

### 👷 Build changes

* merge branch 'bump/hpcflow' into fix/surrogate-tidy
* update binary download links file [skip ci]


<a name="v0.3.0a198"></a>
## [v0.3.0a198](https://github.com/hpcflow/matflow/compare/v0.3.0a197...v0.3.0a198) - 2025.11.14

### ♻ Code Refactoring

* move build_surrogate task schemas
* defer imports

### ✨ Features

* bump hpcflow version
* use surrogat demo data
* add `perform_inference` task
* add fit_surrogate task
* initial surrogate model support

### 🐛 Bug Fixes

* missing lock
* indent!

### 👷 Build changes

* merge in develop
* merge in develop
* update binary download links file [skip ci]


<a name="v0.3.0a197"></a>
## [v0.3.0a197](https://github.com/hpcflow/matflow/compare/v0.3.0a196...v0.3.0a197) - 2025.11.14

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a196"></a>
## [v0.3.0a196](https://github.com/hpcflow/matflow/compare/v0.3.0a195...v0.3.0a196) - 2025.11.12

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a195"></a>
## [v0.3.0a195](https://github.com/hpcflow/matflow/compare/v0.3.0a194...v0.3.0a195) - 2025.11.10

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a194"></a>
## [v0.3.0a194](https://github.com/hpcflow/matflow/compare/v0.3.0a193...v0.3.0a194) - 2025.11.10

### ✨ Features

* bump hpcflow version
* continue supporting DAMASK v3.0.0-alpha7 (requires https://github.com/hpcflow/hpcflow-new/pull/892)
* add multistep random loadcase with interpolation

### 🐛 Bug Fixes

* combining support for old and new DAMASK
* update damask high-concurrency schema
* DAMASK command line for v3.0.2
* writing empty damask numerics file

### 👷 Build changes

* merge branch 'bump/hpcflow' into software/damask_beta0
* merge branch 'develop' into software/damask_beta0
* update binary download links file [skip ci]
* merge in develop

### 🔄 Updates

* support damask v3 beta0


<a name="v0.3.0a193"></a>
## [v0.3.0a193](https://github.com/hpcflow/matflow/compare/v0.3.0a192...v0.3.0a193) - 2025.11.10

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a192"></a>
## [v0.3.0a192](https://github.com/hpcflow/matflow/compare/v0.3.0a191...v0.3.0a192) - 2025.11.10

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a191"></a>
## [v0.3.0a191](https://github.com/hpcflow/matflow/compare/v0.3.0a190...v0.3.0a191) - 2025.11.06

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a190"></a>
## [v0.3.0a190](https://github.com/hpcflow/matflow/compare/v0.3.0a189...v0.3.0a190) - 2025.11.06

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a189"></a>
## [v0.3.0a189](https://github.com/hpcflow/matflow/compare/v0.3.0a188...v0.3.0a189) - 2025.11.05

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a188"></a>
## [v0.3.0a188](https://github.com/hpcflow/matflow/compare/v0.3.0a187...v0.3.0a188) - 2025.11.05

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a187"></a>
## [v0.3.0a187](https://github.com/hpcflow/matflow/compare/v0.3.0a186...v0.3.0a187) - 2025.11.04

### ✨ Features

* bump hpcflow version

### 🐛 Bug Fixes

* to reflect changes in default input sources behaviour in hpcflow

### 👷 Build changes

* merge branch 'bump/hpcflow' into fix/default-inp-sources
* update binary download links file [skip ci]


<a name="v0.3.0a186"></a>
## [v0.3.0a186](https://github.com/hpcflow/matflow/compare/v0.3.0a185...v0.3.0a186) - 2025.10.29

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a185"></a>
## [v0.3.0a185](https://github.com/hpcflow/matflow/compare/v0.3.0a184...v0.3.0a185) - 2025.10.28

### ✨ Features

* add support for specifying DAMASK `initial_conditions`

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a184"></a>
## [v0.3.0a184](https://github.com/hpcflow/matflow/compare/v0.3.0a183...v0.3.0a184) - 2025.10.28

### ✨ Features

* bump hpcflow version
* bump hpcflow version
* bump hpcflow version
* bump hpcflow version
* bump hpcflow version
* bump hpcflow version
* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a183"></a>
## [v0.3.0a183](https://github.com/hpcflow/matflow/compare/v0.3.0a182...v0.3.0a183) - 2025.09.22

### ✨ Features

* bump hpcflow version
* bump hpcflow version
* bump hpcflow version
* bump hpcflow version
* bump hpcflow version

### 🐛 Bug Fixes

* add builtin jinja templates to pyinstaller hook

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a182"></a>
## [v0.3.0a182](https://github.com/hpcflow/matflow/compare/v0.3.0a181...v0.3.0a182) - 2025.08.12

### ✨ Features

* bump hpcflow version
* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a181"></a>
## [v0.3.0a181](https://github.com/hpcflow/matflow/compare/v0.3.0a180...v0.3.0a181) - 2025.08.07

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a180"></a>
## [v0.3.0a180](https://github.com/hpcflow/matflow/compare/v0.3.0a179...v0.3.0a180) - 2025.08.07

### ✨ Features

* bump hpcflow version
* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a179"></a>
## [v0.3.0a179](https://github.com/hpcflow/matflow/compare/v0.3.0a178...v0.3.0a179) - 2025.08.01

### ✨ Features

* bump hpcflow version
* bump hpcflow version
* bump hpcflow version
* bump hpcflow version
* bump hpcflow version
* bump hpcflow version
* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a178"></a>
## [v0.3.0a178](https://github.com/hpcflow/matflow/compare/v0.3.0a177...v0.3.0a178) - 2025.07.14

### ♻ Code Refactoring

* ensure both `target_def_grad_(rate)` and `strain_(rate)` are populated in `LoadStep.uniaxial`

### ✨ Features

* add `target_strain` and `target_strain_rate` args to `LoadStep.unaxial` for convenience

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a177"></a>
## [v0.3.0a177](https://github.com/hpcflow/matflow/compare/v0.3.0a176...v0.3.0a177) - 2025.07.14

### ✨ Features

* bump hpcflow version
* bump hpcflow version
* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a176"></a>
## [v0.3.0a176](https://github.com/hpcflow/matflow/compare/v0.3.0a175...v0.3.0a176) - 2025.06.23

### 🐛 Bug Fixes

* missing import!
* allow failure on macos for a test that gets rate-limited by github


<a name="v0.3.0a175"></a>
## [v0.3.0a175](https://github.com/hpcflow/matflow/compare/v0.3.0a174...v0.3.0a175) - 2025.06.23

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a174"></a>
## [v0.3.0a174](https://github.com/hpcflow/matflow/compare/v0.3.0a173...v0.3.0a174) - 2025.06.23

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a173"></a>
## [v0.3.0a173](https://github.com/hpcflow/matflow/compare/v0.3.0a172...v0.3.0a173) - 2025.06.02

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a172"></a>
## [v0.3.0a172](https://github.com/hpcflow/matflow/compare/v0.3.0a171...v0.3.0a172) - 2025.05.29

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a171"></a>
## [v0.3.0a171](https://github.com/hpcflow/matflow/compare/v0.3.0a170...v0.3.0a171) - 2025.05.29

### 🐛 Bug Fixes

* perturbations is a list in `SingleCrystalParameters`

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a170"></a>
## [v0.3.0a170](https://github.com/hpcflow/matflow/compare/v0.3.0a169...v0.3.0a170) - 2025.05.28

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a169"></a>
## [v0.3.0a169](https://github.com/hpcflow/matflow/compare/v0.3.0a168...v0.3.0a169) - 2025.05.28

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a168"></a>
## [v0.3.0a168](https://github.com/hpcflow/matflow/compare/v0.3.0a167...v0.3.0a168) - 2025.05.27

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a167"></a>
## [v0.3.0a167](https://github.com/hpcflow/matflow/compare/v0.3.0a166...v0.3.0a167) - 2025.05.21

### ✨ Features

* bump hpcflow version
* bump hpcflow version
* bump hpcflow version
* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a166"></a>
## [v0.3.0a166](https://github.com/hpcflow/matflow/compare/v0.3.0a165...v0.3.0a166) - 2025.05.20

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a165"></a>
## [v0.3.0a165](https://github.com/hpcflow/matflow/compare/v0.3.0a164...v0.3.0a165) - 2025.05.20

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a164"></a>
## [v0.3.0a164](https://github.com/hpcflow/matflow/compare/v0.3.0a163...v0.3.0a164) - 2025.05.16

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a163"></a>
## [v0.3.0a163](https://github.com/hpcflow/matflow/compare/v0.3.0a162...v0.3.0a163) - 2025.05.15

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a162"></a>
## [v0.3.0a162](https://github.com/hpcflow/matflow/compare/v0.3.0a161...v0.3.0a162) - 2025.05.14

### ✨ Features

* added optional columns parameter to the from_file methods in microstructure seeds
* add non-periodic option to generate volume element by voronoi

### 👷 Build changes

* merge branch 'develop' into feat/microstructure_generation
* update binary download links file [skip ci]


<a name="v0.3.0a161"></a>
## [v0.3.0a161](https://github.com/hpcflow/matflow/compare/v0.3.0a160...v0.3.0a161) - 2025.05.13

### 🐛 Bug Fixes

* missing import
* failing macos (built executable) test due to rate limit


<a name="v0.3.0a160"></a>
## [v0.3.0a160](https://github.com/hpcflow/matflow/compare/v0.3.0a159...v0.3.0a160) - 2025.05.13

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a159"></a>
## [v0.3.0a159](https://github.com/hpcflow/matflow/compare/v0.3.0a158...v0.3.0a159) - 2025.05.07

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a158"></a>
## [v0.3.0a158](https://github.com/hpcflow/matflow/compare/v0.3.0a157...v0.3.0a158) - 2025.05.07

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a157"></a>
## [v0.3.0a157](https://github.com/hpcflow/matflow/compare/v0.3.0a156...v0.3.0a157) - 2025.05.06

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a156"></a>
## [v0.3.0a156](https://github.com/hpcflow/matflow/compare/v0.3.0a155...v0.3.0a156) - 2025.05.02

### ✨ Features

* bump hpcflow version
* bump hpcflow version
* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a155"></a>
## [v0.3.0a155](https://github.com/hpcflow/matflow/compare/v0.3.0a154...v0.3.0a155) - 2025.04.15

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a154"></a>
## [v0.3.0a154](https://github.com/hpcflow/matflow/compare/v0.3.0a153...v0.3.0a154) - 2025.04.14

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a153"></a>
## [v0.3.0a153](https://github.com/hpcflow/matflow/compare/v0.3.0a152...v0.3.0a153) - 2025.04.14

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a152"></a>
## [v0.3.0a152](https://github.com/hpcflow/matflow/compare/v0.3.0a151...v0.3.0a152) - 2025.04.11

### ✨ Features

* support failure handling in subset sim workflows
* add initial multi-level (two-level) MCMC subset-sim workflow
* add subset-sim DAMASK-Mg adaptive proposal workflow
* add toy model adaptive subset-sim workflow that uses a non-Python performance func
* split subset-sim workflows into Al and Mg
* add bool parameter to remove DAMASK hdf5 file in get_yield_stress OFP
* add task generate_next_state_CS for subset-infinity/conditional sampling
* add task to plot IPF with MTEX
* add acceptance rate and propoal stddev parameter to subset workflows
* add variations of subset simulation workflow
* use `combine_scripts` and loop termination condition in subset sim workflow
* update subset simulation demo workflow, simplify parameters
* initial implementation of subset simulation

### 🐛 Bug Fixes

* some updates to SuS workflows
* subset_simulation parameter flow tests
* better support 1D subset-simulation problems
* test test_subset_sim_DAMASK_Mg_two_level_parameter_flow
* reuse env to reduce number of jobscripts in subset-sim two-level DAMASK
* allow using pre-defined orientations in Dream 3D stats generator
* delete damask HDF5 files in subset-sim workflows
* quaternion vector sign in MTEX plot-IPF script
* add missing scripts for adaptive subset-infinity
* retrieval of loop iteration index in `collate_results`
* improvments to DAMASK subset workflow
* prevent `geom_load.hdf5` saving as artifact in `yield_stress` output file parser
* update subset workflow to speed up MMA
* logging in subset sim workflow script
* **subset:** temp comment out logs and prints for now

### 👷 Build changes

* update binary download links file [skip ci]
* merge branch 'develop' into uq/subset-simulation
* merge branch 'develop' into uq/subset-simulation
* merge branch 'develop' into uq/subset-simulation
* merge branch 'develop' into uq/subset-simulation
* merge branch 'develop' into uq/subset-simulation
* merge branch 'develop' into uq/subset-simulation
* merge branch 'develop' into uq/subset-simulation


<a name="v0.3.0a151"></a>
## [v0.3.0a151](https://github.com/hpcflow/matflow/compare/v0.3.0a150...v0.3.0a151) - 2025.04.10

### ✨ Features

* bump hpcflow version
* support python 3.13, and use it github actions workflows

### 🐛 Bug Fixes

* run poetry lock
* do not trigger testing on PR edit event

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a150"></a>
## [v0.3.0a150](https://github.com/hpcflow/matflow/compare/v0.3.0a149...v0.3.0a150) - 2025.04.09

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a149"></a>
## [v0.3.0a149](https://github.com/hpcflow/matflow/compare/v0.3.0a148...v0.3.0a149) - 2025.04.07

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a148"></a>
## [v0.3.0a148](https://github.com/hpcflow/matflow/compare/v0.3.0a147...v0.3.0a148) - 2025.04.06

### ✨ Features

* bump hpcflow version
* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a147"></a>
## [v0.3.0a147](https://github.com/hpcflow/matflow/compare/v0.3.0a146...v0.3.0a147) - 2025.04.06

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a146"></a>
## [v0.3.0a146](https://github.com/hpcflow/matflow/compare/v0.3.0a145...v0.3.0a146) - 2025.04.06

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a145"></a>
## [v0.3.0a145](https://github.com/hpcflow/matflow/compare/v0.3.0a144...v0.3.0a145) - 2025.03.30

### ✨ Features

* bump hpcflow version


<a name="v0.3.0a144"></a>
## [v0.3.0a144](https://github.com/hpcflow/matflow/compare/v0.3.0a143...v0.3.0a144) - 2025.03.29

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a143"></a>
## [v0.3.0a143](https://github.com/hpcflow/matflow/compare/v0.3.0a142...v0.3.0a143) - 2025.03.28

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a142"></a>
## [v0.3.0a142](https://github.com/hpcflow/matflow/compare/v0.3.0a141...v0.3.0a142) - 2025.03.28

### 🐛 Bug Fixes

* fix scipy pyinstaller issue


<a name="v0.3.0a141"></a>
## [v0.3.0a141](https://github.com/hpcflow/matflow/compare/v0.3.0a140...v0.3.0a141) - 2025.03.28

### ✨ Features

* bump hpcflow version
* bump hpcflow version

### 🐛 Bug Fixes

* update envs examples
* sync upstream shared docs and GHAs workflows
* sync upstream shared docs and GHAs workflows


<a name="v0.3.0a140"></a>
## [v0.3.0a140](https://github.com/hpcflow/matflow/compare/v0.3.0a139...v0.3.0a140) - 2025.03.05


<a name="v0.3.0a139"></a>
## [v0.3.0a139](https://github.com/hpcflow/matflow/compare/v0.3.0a138...v0.3.0a139) - 2025.02.03

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a138"></a>
## [v0.3.0a138](https://github.com/hpcflow/matflow/compare/v0.3.0a137...v0.3.0a138) - 2025.01.17

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a137"></a>
## [v0.3.0a137](https://github.com/hpcflow/matflow/compare/v0.3.0a136...v0.3.0a137) - 2024.12.08

### ♻ Code Refactoring

* reuse util function from hpcflow

### 🐛 Bug Fixes

* add missing import
* add tests for YAML-initialising load case, seeds, orientations

### 👷 Build changes

* merge branch 'develop' into test/params
* update binary download links file [skip ci]


<a name="v0.3.0a136"></a>
## [v0.3.0a136](https://github.com/hpcflow/matflow/compare/v0.3.0a135...v0.3.0a136) - 2024.12.08

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a135"></a>
## [v0.3.0a135](https://github.com/hpcflow/matflow/compare/v0.3.0a134...v0.3.0a135) - 2024.12.06

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a134"></a>
## [v0.3.0a134](https://github.com/hpcflow/matflow/compare/v0.3.0a133...v0.3.0a134) - 2024.12.05

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a133"></a>
## [v0.3.0a133](https://github.com/hpcflow/matflow/compare/v0.3.0a132...v0.3.0a133) - 2024.12.05

### ✨ Features

* bump hpcflow version
* bump hpcflow version
* bump hpcflow version

### 🐛 Bug Fixes

* centOS GHAs

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a132"></a>
## [v0.3.0a132](https://github.com/hpcflow/matflow/compare/v0.3.0a131...v0.3.0a132) - 2024.11.14

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a131"></a>
## [v0.3.0a131](https://github.com/hpcflow/matflow/compare/v0.3.0a130...v0.3.0a131) - 2024.10.24

### 🐛 Bug Fixes

* enable compatibility with new DAMASK Grid variable

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a130"></a>
## [v0.3.0a130](https://github.com/hpcflow/matflow/compare/v0.3.0a129...v0.3.0a130) - 2024.10.23

### ✨ Features

* bump hpcflow version
* bump hpcflow version

### 🐛 Bug Fixes

* allow using pre-defined orientations in Dream 3D stats generator

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a129"></a>
## [v0.3.0a129](https://github.com/hpcflow/matflow/compare/v0.3.0a128...v0.3.0a129) - 2024.07.14

### ✨ Features

* bump hpcflow version
* add a task schema for damask simulation that uses fewer parameters (and so files)

### 🐛 Bug Fixes

* update GHA workflows
* update GHA workflows

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a128"></a>
## [v0.3.0a128](https://github.com/hpcflow/matflow/compare/v0.3.0a127...v0.3.0a128) - 2024.07.01

### 🐛 Bug Fixes

* bump pyinstaller, try to fix build error


<a name="v0.3.0a127"></a>
## [v0.3.0a127](https://github.com/hpcflow/matflow/compare/v0.3.0a126...v0.3.0a127) - 2024.07.01

### 🐛 Bug Fixes

* quaternion vector sign in MTEX scripts

### 👷 Build changes

* merge branch 'fix/mtex-oris' of https://github.com/hpcflow/matflow-new into fix/mtex-oris
* change back to LF endings
* merge develop
* bump deps
* update binary download links file [skip ci]


<a name="v0.3.0a126"></a>
## [v0.3.0a126](https://github.com/hpcflow/matflow/compare/v0.3.0a125...v0.3.0a126) - 2024.06.30

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a125"></a>
## [v0.3.0a125](https://github.com/hpcflow/matflow/compare/v0.3.0a124...v0.3.0a125) - 2024.05.15

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a124"></a>
## [v0.3.0a124](https://github.com/hpcflow/matflow/compare/v0.3.0a123...v0.3.0a124) - 2024.05.13

### ✨ Features

* bump hpcflow version
* bump hpcflow version
* bump hpcflow version

### 👷 Build changes

* sync GHA updates
* update binary download links file [skip ci]


<a name="v0.3.0a123"></a>
## [v0.3.0a123](https://github.com/hpcflow/matflow/compare/v0.3.0a122...v0.3.0a123) - 2024.05.01

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a122"></a>
## [v0.3.0a122](https://github.com/hpcflow/matflow/compare/v0.3.0a121...v0.3.0a122) - 2024.04.28

### ✨ Features

* bump hpcflow version

### 🐛 Bug Fixes

* add a download-artifact[@v3](https://github.com/v3) step in release-github-PyPI to grab CentOS (docker) built executable which cannot use upload-artifact[@v4](https://github.com/v4)

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a121"></a>
## [v0.3.0a121](https://github.com/hpcflow/matflow/compare/v0.3.0a120...v0.3.0a121) - 2024.04.28

### ✨ Features

* bump hpcflow version
* bump hpcflow version
* bump hpcflow version
* bump hpcflow version

### 👷 Build changes

* sync GHA updates
* update binary download links file [skip ci]


<a name="v0.3.0a120"></a>
## [v0.3.0a120](https://github.com/hpcflow/matflow/compare/v0.3.0a119...v0.3.0a120) - 2024.04.09

### ✨ Features

* bump hpcflow version
* bump hpcflow version

### 🐛 Bug Fixes

* typos in `LoadStep`

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a119"></a>
## [v0.3.0a119](https://github.com/hpcflow/matflow/compare/v0.3.0a118...v0.3.0a119) - 2024.04.05

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a118"></a>
## [v0.3.0a118](https://github.com/hpcflow/matflow/compare/v0.3.0a117...v0.3.0a118) - 2024.03.14

### ♻ Code Refactoring

* remove unused sentry dep

### ✨ Features

* bump hpcflow version
* bump hpcflow version

### 🐛 Bug Fixes

* remove unused imports
* defer matplotlib import to speed up import time

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a117"></a>
## [v0.3.0a117](https://github.com/hpcflow/matflow/compare/v0.3.0a116...v0.3.0a117) - 2024.03.13

### ✨ Features

* bump hpcflow version

### 🐛 Bug Fixes

* add default repeats value to string variable substitution workflow

### 👷 Build changes

* sync upstream GHA templates
* update binary download links file [skip ci]
* sync upstream GHA templates


<a name="v0.3.0a116"></a>
## [v0.3.0a116](https://github.com/hpcflow/matflow/compare/v0.3.0a115...v0.3.0a116) - 2024.03.13

### 👷 Build changes

* update binary download links file [skip ci]
* sync upstream GHA templates


<a name="v0.3.0a115"></a>
## [v0.3.0a115](https://github.com/hpcflow/matflow/compare/v0.3.0a114...v0.3.0a115) - 2024.03.13

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a114"></a>
## [v0.3.0a114](https://github.com/hpcflow/matflow/compare/v0.3.0a113...v0.3.0a114) - 2024.02.19

### ✨ Features

* bump hpcflow
* bump hpcflow version

### 👷 Build changes

* fix poetry lock
* sync upstream GHA templates
* bump highest supported python to 3.12
* update binary download links file [skip ci]


<a name="v0.3.0a113"></a>
## [v0.3.0a113](https://github.com/hpcflow/matflow/compare/v0.3.0a112...v0.3.0a113) - 2024.01.16

### ✨ Features

* implement sample_texture_random using mtex

### 🐛 Bug Fixes

* add link to schema documentation
* add README tick to show workflow implemented
* remove unused function

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a112"></a>
## [v0.3.0a112](https://github.com/hpcflow/matflow/compare/v0.3.0a111...v0.3.0a112) - 2024.01.16

### ✨ Features

* implement sample_orientation_from_CRC workflow

### 🐛 Bug Fixes

* add link to documentation
* update README to show workflow is implemented
* make function match file name

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a111"></a>
## [v0.3.0a111](https://github.com/hpcflow/matflow/compare/v0.3.0a110...v0.3.0a111) - 2024.01.16

### ✨ Features

* implement sample_orientations_from_CTF workflow

### 🐛 Bug Fixes

* add link to schema documentation
* update README to indicate implemented workflow

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a110"></a>
## [v0.3.0a110](https://github.com/hpcflow/matflow/compare/v0.3.0a109...v0.3.0a110) - 2024.01.04

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a109"></a>
## [v0.3.0a109](https://github.com/hpcflow/matflow/compare/v0.3.0a108...v0.3.0a109) - 2024.01.03


<a name="v0.3.0a108"></a>
## [v0.3.0a108](https://github.com/hpcflow/matflow/compare/v0.3.0a107...v0.3.0a108) - 2023.12.12

### ✨ Features

* implement 'sample texture from crc file' using mtex

### 🐛 Bug Fixes

* use demo-data in `sample_texture_CRC_file`

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a107"></a>
## [v0.3.0a107](https://github.com/hpcflow/matflow/compare/v0.3.0a106...v0.3.0a107) - 2023.12.08

### 🐛 Bug Fixes

* demo workflow texture symmetry in simulate_yield_surface_2D_brass
* material parameters in RVE_extrusion demo workflows

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a106"></a>
## [v0.3.0a106](https://github.com/hpcflow/matflow/compare/v0.3.0a105...v0.3.0a106) - 2023.12.07

### 🐛 Bug Fixes

* whitespace


<a name="v0.3.0a105"></a>
## [v0.3.0a105](https://github.com/hpcflow/matflow/compare/v0.3.0a104...v0.3.0a105) - 2023.12.07

### 🐛 Bug Fixes

* whitespace


<a name="v0.3.0a104"></a>
## [v0.3.0a104](https://github.com/hpcflow/matflow/compare/v0.3.0a103...v0.3.0a104) - 2023.12.07

### ✨ Features

* modify VE grid size using damask

### 🐛 Bug Fixes

* whitespace and readme table links

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a103"></a>
## [v0.3.0a103](https://github.com/hpcflow/matflow/compare/v0.3.0a102...v0.3.0a103) - 2023.12.07

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a102"></a>
## [v0.3.0a102](https://github.com/hpcflow/matflow/compare/v0.3.0a101...v0.3.0a102) - 2023.12.04

### ✨ Features

* add scale_morphology parameter to generate VE voronoi

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a101"></a>
## [v0.3.0a101](https://github.com/hpcflow/matflow/compare/v0.3.0a100...v0.3.0a101) - 2023.11.22

### ✨ Features

* bump hpcflow version

### 🐛 Bug Fixes

* add missing env stub

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a100"></a>
## [v0.3.0a100](https://github.com/hpcflow/matflow/compare/v0.3.0a99...v0.3.0a100) - 2023.11.22

### ✨ Features

* bump hpcflow version
* update RVE_extrusion demos to include DAMASK sim
* bump hpcflow version
* add damask numerics file and example
* add `modify_VE_add_buffer_zones` task schema
* add `generate_volume_element_extrusion` task schema
* bump hpcflow version
* add `load_microstructure` task schema using DefDAP

### 🐛 Bug Fixes

* remove non-breaking spaces from new demo workflows
* numerics parameter name in new demo workflows

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a99"></a>
## [v0.3.0a99](https://github.com/hpcflow/matflow/compare/v0.3.0a98...v0.3.0a99) - 2023.11.21

### ✨ Features

* parse dream_3D volume element
* add task schema generate_volume_element_from_statistics

### 🐛 Bug Fixes

* add validation of new VE
* remove unused import
* save dream3d files in workflow directory
* bug in `LoadStep.plane_strain` class method; fix [#194](https://github.com/hpcflow/matflow/issues/194)

### 👷 Build changes

* merge develop
* update binary download links file [skip ci]


<a name="v0.3.0a98"></a>
## [v0.3.0a98](https://github.com/hpcflow/matflow/compare/v0.3.0a97...v0.3.0a98) - 2023.11.20

### ✨ Features

* bump hpcflow version
* bump hpcflow version
* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a97"></a>
## [v0.3.0a97](https://github.com/hpcflow/matflow/compare/v0.3.0a96...v0.3.0a97) - 2023.11.20

### ✨ Features

* bump hpcflow version
* improve task schema Sphinx docs

### 🐛 Bug Fixes

* remove extraneous template components

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a96"></a>
## [v0.3.0a96](https://github.com/hpcflow/matflow/compare/v0.3.0a95...v0.3.0a96) - 2023.11.17

### ✨ Features

* bump hpcflow version
* bump hpcflow version
* add demo workflow to show passing damask input files directly

### 🐛 Bug Fixes

* add rule to damask_viz_result output file parser
* use random orientations if none passed to `MicrostructureSeeds`

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a95"></a>
## [v0.3.0a95](https://github.com/hpcflow/matflow/compare/v0.3.0a94...v0.3.0a95) - 2023.11.13

### ✨ Features

* bump hpcflow version
* add WIP demo workflow for simulating a known-texture yield surface
* add schema visualise_volume_element

### 🐛 Bug Fixes

* build-exes when only build dirs

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a94"></a>
## [v0.3.0a94](https://github.com/hpcflow/matflow/compare/v0.3.0a93...v0.3.0a94) - 2023.11.13

### ✨ Features

* add schema sample_texture_from_model_ODF

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a93"></a>
## [v0.3.0a93](https://github.com/hpcflow/matflow/compare/v0.3.0a92...v0.3.0a93) - 2023.11.13

### ✨ Features

* support specifying damask solver

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a92"></a>
## [v0.3.0a92](https://github.com/hpcflow/matflow/compare/v0.3.0a91...v0.3.0a92) - 2023.11.11

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a91"></a>
## [v0.3.0a91](https://github.com/hpcflow/matflow/compare/v0.3.0a90...v0.3.0a91) - 2023.11.11

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a90"></a>
## [v0.3.0a90](https://github.com/hpcflow/matflow/compare/v0.3.0a89...v0.3.0a90) - 2023.11.10

### ✨ Features

* add demo fitting workflow
* add `SingleCrystalParameters` class
* add read_tensile_test

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a89"></a>
## [v0.3.0a89](https://github.com/hpcflow/matflow/compare/v0.3.0a88...v0.3.0a89) - 2023.11.10

### ✨ Features

* bump hpcflow version
* bump hpcflow version


<a name="v0.3.0a88"></a>
## [v0.3.0a88](https://github.com/hpcflow/matflow/compare/v0.3.0a87...v0.3.0a88) - 2023.11.08

### 🐛 Bug Fixes

* remove unused import
* parse masked arrays from lists in `LoadStep`

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a87"></a>
## [v0.3.0a87](https://github.com/hpcflow/matflow/compare/v0.3.0a86...v0.3.0a87) - 2023.11.07

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a86"></a>
## [v0.3.0a86](https://github.com/hpcflow/matflow/compare/v0.3.0a85...v0.3.0a86) - 2023.11.06

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a85"></a>
## [v0.3.0a85](https://github.com/hpcflow/matflow/compare/v0.3.0a84...v0.3.0a85) - 2023.11.06

### ✨ Features

* bump hpcflow version

### 🐛 Bug Fixes

* make_vers_switcher invocation

### 👷 Build changes

* merge upstream
* update binary download links file [skip ci]


<a name="v0.3.0a84"></a>
## [v0.3.0a84](https://github.com/hpcflow/matflow/compare/v0.3.0a83...v0.3.0a84) - 2023.11.06

### ♻ Code Refactoring

* move example data files

### ✨ Features

* bump hpcflow version
* bump hpcflow version

### 👷 Build changes

* update gitignore
* update binary download links file [skip ci]


<a name="v0.3.0a83"></a>
## [v0.3.0a83](https://github.com/hpcflow/matflow/compare/v0.3.0a82...v0.3.0a83) - 2023.11.05

### ✨ Features

* bump hpcflow version

### 🐛 Bug Fixes

* merge from upstream

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a82"></a>
## [v0.3.0a82](https://github.com/hpcflow/matflow/compare/v0.3.0a81...v0.3.0a82) - 2023.11.05

### ✨ Features

* add demo-data
* bump hpcflow version

### 🐛 Bug Fixes

* demo_data_dir

### 👷 Build changes

* merge upstream python-release-workflow
* update binary download links file [skip ci]


<a name="v0.3.0a81"></a>
## [v0.3.0a81](https://github.com/hpcflow/matflow/compare/v0.3.0a80...v0.3.0a81) - 2023.11.04

### ✨ Features

* bump hpcflow version
* bump hpcflow version

### 🐛 Bug Fixes

* update conftest.py
* missing `BaseApp` attributes

### 👷 Build changes

* merge upstream python-release-workflow
* update binary download links file [skip ci]


<a name="v0.3.0a80"></a>
## [v0.3.0a80](https://github.com/hpcflow/matflow/compare/v0.3.0a79...v0.3.0a80) - 2023.10.26

### ✨ Features

* bump hpcflow version
* add plot_pole_figures

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a79"></a>
## [v0.3.0a79](https://github.com/hpcflow/matflow/compare/v0.3.0a78...v0.3.0a79) - 2023.10.13

### ✨ Features

* bump hpcflow version
* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a78"></a>
## [v0.3.0a78](https://github.com/hpcflow/matflow/compare/v0.3.0a77...v0.3.0a78) - 2023.10.11

### 🐛 Bug Fixes

* replaced head_ref with ref_name to prevent fail if branch is deleted

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a77"></a>
## [v0.3.0a77](https://github.com/hpcflow/matflow/compare/v0.3.0a76...v0.3.0a77) - 2023.10.11

### ✨ Features

* add task method sample_texture from_ODF_mat_file with MTEX

### 🐛 Bug Fixes

* sample_texture task schema rules

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a76"></a>
## [v0.3.0a76](https://github.com/hpcflow/matflow/compare/v0.3.0a75...v0.3.0a76) - 2023.10.11

### 🐛 Bug Fixes

* test_direct_sub schemas to schema
* missing jinja raw

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a75"></a>
## [v0.3.0a75](https://github.com/hpcflow/matflow/compare/v0.3.0a74...v0.3.0a75) - 2023.10.09

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a74"></a>
## [v0.3.0a74](https://github.com/hpcflow/matflow/compare/v0.3.0a73...v0.3.0a74) - 2023.10.09

### ♻ Code Refactoring

* Sync workflows and docs with remotes.
* conf.py include only app specific, and imports config_common

### 🐛 Bug Fixes

* "path: resources.os_name"

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a73"></a>
## [v0.3.0a73](https://github.com/hpcflow/matflow/compare/v0.3.0a72...v0.3.0a73) - 2023.10.08

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a72"></a>
## [v0.3.0a72](https://github.com/hpcflow/matflow/compare/v0.3.0a71...v0.3.0a72) - 2023.09.25

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a71"></a>
## [v0.3.0a71](https://github.com/hpcflow/matflow/compare/v0.3.0a70...v0.3.0a71) - 2023.09.25

### ✨ Features

* bump hpcflow version
* add fit yield func demo workflow
* bump hpcflow version

### 🐛 Bug Fixes

* demo_sleep remove abortable for now; fails on some powershell

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a70"></a>
## [v0.3.0a70](https://github.com/hpcflow/matflow/compare/v0.3.0a69...v0.3.0a70) - 2023.09.24

### ✨ Features

* update schemas
* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a69"></a>
## [v0.3.0a69](https://github.com/hpcflow/matflow/compare/v0.3.0a68...v0.3.0a69) - 2023.09.22

### ✨ Features

* bump hpcflow version
* bump hpcflow version

### 🐛 Bug Fixes

* schemas ref again
* schemas ref

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a68"></a>
## [v0.3.0a68](https://github.com/hpcflow/matflow/compare/v0.3.0a67...v0.3.0a68) - 2023.09.22

### ✨ Features

* add MicrostructureSeeds.show`

### 🐛 Bug Fixes

* demo workflow upstream change

### 👷 Build changes

* update lock
* update binary download links file [skip ci]


<a name="v0.3.0a67"></a>
## [v0.3.0a67](https://github.com/hpcflow/matflow/compare/v0.3.0a66...v0.3.0a67) - 2023.09.21

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a66"></a>
## [v0.3.0a66](https://github.com/hpcflow/matflow/compare/v0.3.0a65...v0.3.0a66) - 2023.09.21

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a65"></a>
## [v0.3.0a65](https://github.com/hpcflow/matflow/compare/v0.3.0a64...v0.3.0a65) - 2023.09.20

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a64"></a>
## [v0.3.0a64](https://github.com/hpcflow/matflow/compare/v0.3.0a63...v0.3.0a64) - 2023.09.20

### ✨ Features

* Adds script to configure and sync remotes

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a63"></a>
## [v0.3.0a63](https://github.com/hpcflow/matflow/compare/v0.3.0a62...v0.3.0a63) - 2023.09.20

### ✨ Features

* bump hpcflow version
* bump hpcflow version
* bump hpcflow version

### 🐛 Bug Fixes

* action rule path

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a62"></a>
## [v0.3.0a62](https://github.com/hpcflow/matflow/compare/v0.3.0a61...v0.3.0a62) - 2023.09.06

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a61"></a>
## [v0.3.0a61](https://github.com/hpcflow/matflow/compare/v0.3.0a60...v0.3.0a61) - 2023.09.06

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a60"></a>
## [v0.3.0a60](https://github.com/hpcflow/matflow/compare/v0.3.0a59...v0.3.0a60) - 2023.09.03

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a59"></a>
## [v0.3.0a59](https://github.com/hpcflow/matflow/compare/v0.3.0a58...v0.3.0a59) - 2023.08.30

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a58"></a>
## [v0.3.0a58](https://github.com/hpcflow/matflow/compare/v0.3.0a57...v0.3.0a58) - 2023.08.30

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a57"></a>
## [v0.3.0a57](https://github.com/hpcflow/matflow/compare/v0.3.0a56...v0.3.0a57) - 2023.08.30

### ✨ Features

* bump hpcflow version
* bump hpcflow version

### 🐛 Bug Fixes

* try demo workflow file output in docs

### 👷 Build changes

* update poetry lock
* update binary download links file [skip ci]


<a name="v0.3.0a56"></a>
## [v0.3.0a56](https://github.com/hpcflow/matflow/compare/v0.3.0a55...v0.3.0a56) - 2023.08.29

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a55"></a>
## [v0.3.0a55](https://github.com/hpcflow/matflow/compare/v0.3.0a54...v0.3.0a55) - 2023.08.28

### ✨ Features

* bump hpcflow version

### 🐛 Bug Fixes

* docs and add default_known_configs_dir

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a54"></a>
## [v0.3.0a54](https://github.com/hpcflow/matflow/compare/v0.3.0a53...v0.3.0a54) - 2023.08.27

### ✨ Features

* bump hpcflow version

### 🐛 Bug Fixes

* docs link in README

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a53"></a>
## [v0.3.0a53](https://github.com/hpcflow/matflow/compare/v0.3.0a52...v0.3.0a53) - 2023.08.22

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a52"></a>
## [v0.3.0a52](https://github.com/hpcflow/matflow/compare/v0.3.0a51...v0.3.0a52) - 2023.08.21

### ✨ Features

* bump hpcflow version

### 🐛 Bug Fixes

* deps
* add test deps
* **GHA:** testing
* **GHA:** testing

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a51"></a>
## [v0.3.0a51](https://github.com/hpcflow/matflow/compare/v0.3.0a50...v0.3.0a51) - 2023.08.19

### ✨ Features

* bump hpcflow version


<a name="v0.3.0a50"></a>
## [v0.3.0a50](https://github.com/hpcflow/matflow/compare/v0.3.0a49...v0.3.0a50) - 2023.08.19

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a49"></a>
## [v0.3.0a49](https://github.com/hpcflow/matflow/compare/v0.3.0a48...v0.3.0a49) - 2023.08.19

### 🐛 Bug Fixes

* **GHA:** testing

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a48"></a>
## [v0.3.0a48](https://github.com/hpcflow/matflow/compare/v0.3.0a47...v0.3.0a48) - 2023.08.19

### ✨ Features

* bump hpcflow version
* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a47"></a>
## [v0.3.0a47](https://github.com/hpcflow/matflow/compare/v0.3.0a46...v0.3.0a47) - 2023.08.18

### 🐛 Bug Fixes

* bump hpcflow

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a46"></a>
## [v0.3.0a46](https://github.com/hpcflow/matflow/compare/v0.3.0a45...v0.3.0a46) - 2023.08.18

### ♻ Code Refactoring

* allow access to app log in ParameterValue classes

### ✨ Features

* add stub environments
* bump hpcflow version
* bump hpcflow version

### 👷 Build changes

* merge from develop
* update binary download links file [skip ci]


<a name="v0.3.0a45"></a>
## [v0.3.0a45](https://github.com/hpcflow/matflow/compare/v0.3.0a44...v0.3.0a45) - 2023.08.16

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a44"></a>
## [v0.3.0a44](https://github.com/hpcflow/matflow/compare/v0.3.0a43...v0.3.0a44) - 2023.08.15

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a43"></a>
## [v0.3.0a43](https://github.com/hpcflow/matflow/compare/v0.3.0a42...v0.3.0a43) - 2023.08.14

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a42"></a>
## [v0.3.0a42](https://github.com/hpcflow/matflow/compare/v0.3.0a41...v0.3.0a42) - 2023.08.10

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a41"></a>
## [v0.3.0a41](https://github.com/hpcflow/matflow/compare/v0.3.0a40...v0.3.0a41) - 2023.08.09

### ✨ Features

* bump hpcflow version

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a40"></a>
## [v0.3.0a40](https://github.com/hpcflow/matflow/compare/v0.3.0a39...v0.3.0a40) - 2023.08.07

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a39"></a>
## [v0.3.0a39](https://github.com/hpcflow/matflow/compare/v0.3.0a38...v0.3.0a39) - 2023.08.03

### 🐛 Bug Fixes

* docs build

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a38"></a>
## [v0.3.0a38](https://github.com/hpcflow/matflow/compare/v0.3.0a37...v0.3.0a38) - 2023.08.03

### ✨ Features

* initial support of fit yield function workflow

### 🐛 Bug Fixes

* bump hpcflow
* fit_yield_function script, cast zarr arrays to numpy
* update gitignore
* make OrientationRepresentation store-encodable and fix matlab hdf5 orientation export
* flesh out LoadCase and add LoadStep class
* use Orientations-compatible dict in MicrostructureSeeds object

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a37"></a>
## [v0.3.0a37](https://github.com/hpcflow/matflow/compare/v0.3.0a36...v0.3.0a37) - 2023.07.28

### ♻ Code Refactoring

* rename generate_volume_element from_random_voronoi method to from_voronoi

### ✨ Features

* bump hpcflow for groups
* add task dump_all_yield_stresses
* add MicrostructureSeeds parameter class
* refine Orientations

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a36"></a>
## [v0.3.0a36](https://github.com/hpcflow/matflow/compare/v0.3.0a35...v0.3.0a36) - 2023.07.27

### 👷 Build changes

* sync-updates GH Actions workflow templates
* update binary download links file [skip ci]


<a name="v0.3.0a35"></a>
## [v0.3.0a35](https://github.com/hpcflow/matflow/compare/v0.3.0a34...v0.3.0a35) - 2023.07.24

### 🐛 Bug Fixes

* bump hpcflow

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a34"></a>
## [v0.3.0a34](https://github.com/hpcflow/matflow/compare/v0.3.0a33...v0.3.0a34) - 2023.07.20

### ✨ Features

* bump hpcflow
* add orientations parameter to generate_volume_element_random_voronoi
* support non-compiled MTEX scripts as well as compiled scripts
* update task schemas to reflect upstream changes
* add sample_texture task

### 🐛 Bug Fixes

* no need to return ori_data in sample_texture_CTF.m

### 👷 Build changes

* merge from develop
* update binary download links file [skip ci]


<a name="v0.3.0a33"></a>
## [v0.3.0a33](https://github.com/hpcflow/matflow/compare/v0.3.0a32...v0.3.0a33) - 2023.07.18

### 🐛 Bug Fixes

* bump hpcflow for bug fix

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a32"></a>
## [v0.3.0a32](https://github.com/hpcflow/matflow/compare/v0.3.0a31...v0.3.0a32) - 2023.07.17

### ✨ Features

* bump deps
* bump hpcflow

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a31"></a>
## [v0.3.0a31](https://github.com/hpcflow/matflow/compare/v0.3.0a30...v0.3.0a31) - 2023.07.13

### 🐛 Bug Fixes

* bump hpcflow

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a30"></a>
## [v0.3.0a30](https://github.com/hpcflow/matflow/compare/v0.3.0a29...v0.3.0a30) - 2023.07.04

### 🐛 Bug Fixes

* bump deps

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a29"></a>
## [v0.3.0a29](https://github.com/hpcflow/matflow/compare/v0.3.0a28...v0.3.0a29) - 2023.07.03

### 👷 Build changes

* update binary download links file [skip ci]
* update GH Actions workflows
* sync-updates GH Actions workflow templates


<a name="v0.3.0a28"></a>
## [v0.3.0a28](https://github.com/hpcflow/matflow/compare/v0.3.0a27...v0.3.0a28) - 2023.06.30

### 🐛 Bug Fixes

* bump hpcflow

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a27"></a>
## [v0.3.0a27](https://github.com/hpcflow/matflow/compare/v0.3.0a26...v0.3.0a27) - 2023.06.30

### ✨ Features

* add viz to damask task

### 🐛 Bug Fixes

* bump deps

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a26"></a>
## [v0.3.0a26](https://github.com/hpcflow/matflow/compare/v0.3.0a25...v0.3.0a26) - 2023.06.30

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a25"></a>
## [v0.3.0a25](https://github.com/hpcflow/matflow/compare/v0.3.0a24...v0.3.0a25) - 2023.06.29

### 🐛 Bug Fixes

* bump hpcflow

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a24"></a>
## [v0.3.0a24](https://github.com/hpcflow/matflow/compare/v0.3.0a23...v0.3.0a24) - 2023.06.29

### 🐛 Bug Fixes

* version bump for hpcflow

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a23"></a>
## [v0.3.0a23](https://github.com/hpcflow/matflow/compare/v0.3.0a22...v0.3.0a23) - 2023.06.28

### 🐛 Bug Fixes

* loading task schemas without defined envs

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a22"></a>
## [v0.3.0a22](https://github.com/hpcflow/matflow/compare/v0.3.0a21...v0.3.0a22) - 2023.06.28

### ✨ Features

* flesh out simple damask workflow

### 👷 Build changes

* bump lock
* update binary download links file [skip ci]


<a name="v0.3.0a21"></a>
## [v0.3.0a21](https://github.com/hpcflow/matflow/compare/v0.3.0a20...v0.3.0a21) - 2023.05.28

### 🐛 Bug Fixes

* pip install dist name
* **GHA:** add app_name variable

### 👷 Build changes

* bump deps
* update binary download links file [skip ci]


<a name="v0.3.0a20"></a>
## [v0.3.0a20](https://github.com/hpcflow/matflow/compare/v0.3.0a19...v0.3.0a20) - 2023.05.20

### ♻ Code Refactoring

* reflect upstream hpcflow SDK restructure

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a19"></a>
## [v0.3.0a19](https://github.com/hpcflow/matflow/compare/v0.3.0a18...v0.3.0a19) - 2023.05.16

### 🐛 Bug Fixes

* **gha:** update poetry check pre-commit rev

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a18"></a>
## [v0.3.0a18](https://github.com/hpcflow/matflow/compare/v0.3.0a17...v0.3.0a18) - 2023.05.05

### 🐛 Bug Fixes

* hard code damask env for now

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a17"></a>
## [v0.3.0a17](https://github.com/hpcflow/matflow/compare/v0.3.0a16...v0.3.0a17) - 2023.05.05

### 🐛 Bug Fixes

* **gha:** version check


<a name="v0.3.0a16"></a>
## [v0.3.0a16](https://github.com/hpcflow/matflow/compare/v0.3.0a15...v0.3.0a16) - 2023.05.05

### ✨ Features

* start damask support
* capitalise app name

### 🐛 Bug Fixes

* bump deps
* write load case bug
* scripts dir


<a name="v0.3.0a15"></a>
## [v0.3.0a15](https://github.com/hpcflow/matflow/compare/v0.3.0a14...v0.3.0a15) - 2023.05.05

### ✨ Features

* dummy commit

### 🐛 Bug Fixes

* Use standard sphinx code-block commands
* Try specific code-block commands

### 👷 Build changes

* update binary download links file [skip ci]
* update binary download links file [skip ci]


<a name="v0.3.0a14"></a>
## [v0.3.0a14](https://github.com/hpcflow/matflow/compare/v0.3.0a13...v0.3.0a14) - 2023.05.04

### 🐛 Bug Fixes

* change default config dir so it does not conflict with old install

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a13"></a>
## [v0.3.0a13](https://github.com/hpcflow/matflow/compare/v0.3.0a12...v0.3.0a13) - 2023.05.03

### 👷 Build changes

* update pyproject.toml, poetry.lock


<a name="v0.3.0a12"></a>
## [v0.3.0a12](https://github.com/hpcflow/matflow/compare/v0.3.0a11...v0.3.0a12) - 2023.05.01

### 🐛 Bug Fixes

* **pyi:** hook datas typo
* **pyi:** data package
* **pyi:** hidden import


<a name="v0.3.0a11"></a>
## [v0.3.0a11](https://github.com/hpcflow/matflow/compare/v0.3.0a10...v0.3.0a11) - 2023.05.01

### ♻ Code Refactoring

* add api imports

### 🐛 Bug Fixes

* hpcflow api use

### 👷 Build changes

* update deps
* update binary download links file [skip ci]


<a name="v0.3.0a10"></a>
## [v0.3.0a10](https://github.com/hpcflow/matflow/compare/v0.3.0a9...v0.3.0a10) - 2023.04.20

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a9"></a>
## [v0.3.0a9](https://github.com/hpcflow/matflow/compare/v0.3.0a8...v0.3.0a9) - 2023.04.20

### ✨ Features

* Update ubuntu runner for build documentation

### 🐛 Bug Fixes

* fix typo in Configure Poetry in Release WF


<a name="v0.3.0a8"></a>
## [v0.3.0a8](https://github.com/hpcflow/matflow/compare/v0.3.0a7...v0.3.0a8) - 2023.04.19

### ✨ Features

* Add compress scripts for onefile builds

### 👷 Build changes

* Updated gha workflows
* update binary download links file [skip ci]


<a name="v0.3.0a7"></a>
## [v0.3.0a7](https://github.com/hpcflow/matflow/compare/v0.3.0a6...v0.3.0a7) - 2022.11.02

### 👷 Build changes

* update binary download links file [skip ci]
* **GHA:** Update workflow files
* **GHA:** Update workflow template files.


<a name="v0.3.0a6"></a>
## [v0.3.0a6](https://github.com/hpcflow/matflow/compare/v0.3.0a5...v0.3.0a6) - 2022.10.30

### 👷 Build changes

* bump deps
* upstream various
* update binary download links file [skip ci]


<a name="v0.3.0a5"></a>
## [v0.3.0a5](https://github.com/hpcflow/matflow/compare/v0.3.0a4...v0.3.0a5) - 2022.10.20

### 👷 Build changes

* fix release to non-test pypi
* update binary download links file [skip ci]


<a name="v0.3.0a4"></a>
## [v0.3.0a4](https://github.com/hpcflow/matflow/compare/v0.3.0a3...v0.3.0a4) - 2022.10.20

### 👷 Build changes

* merge in develop
* release to non-test PyPI as matflow-new


<a name="v0.3.0a3"></a>
## [v0.3.0a3](https://github.com/hpcflow/matflow/compare/v0.3.0a2...v0.3.0a3) - 2022.10.20

### 🐛 Bug Fixes

* random

### 👷 Build changes

* fix GHA git perms
* update deps
* update poetry
* deps
* update deps
* update GH actions template
* update GH actions template data
* update git perms
* update pyi scripts
* update deps
* update pre-commit
* update pre-commit
* update GH actions workflows
* update deps
* update gitignore
* update binary download links file [skip ci]


<a name="v0.3.0a2"></a>
## [v0.3.0a2](https://github.com/hpcflow/matflow/compare/v0.3.0a1...v0.3.0a2) - 2022.03.21

### ♻ Code Refactoring

* store RunTimeInfo in MatFlow obj

### ✨ Features

* add logging

### 🐛 Bug Fixes

* hpcflow version test

### 👷 Build changes

* revert "bump: 0.3.0a1 → 0.3.0a2 [skip ci]"
* poetry update
* add poetry pre-commit
* delete pyinstaller build dirs
* change commitizen bump message to skip ci
* update binary download links file [skip ci]

### 🔄 Updates

* deps


<a name="v0.3.0a1"></a>
## [v0.3.0a1](https://github.com/hpcflow/matflow/compare/v0.3.0a0...v0.3.0a1) - 2022.03.18

### ✨ Features

* update deps

### 👷 Build changes

* update binary download links file [skip ci]


<a name="v0.3.0a0"></a>
## [v0.3.0a0](https://github.com/hpcflow/matflow/compare/v0.2.26...v0.3.0a0) - 2022.03.18

### ✨ Features

* test dev build

### 👷 Build changes

* reset versions
* initial setup


<a name="v0.2.26"></a>
## [v0.2.26](https://github.com/hpcflow/matflow/compare/v0.2.25...v0.2.26) - 2022.03.18

### 🐛 Bug Fixes

* bug in scripting module
* print full exception from bad output map


<a name="v0.2.25"></a>
## [v0.2.25](https://github.com/hpcflow/matflow/compare/v0.2.24...v0.2.25) - 2021.12.20

### 🐛 Bug Fixes

* prep/proc run options ignored on load


<a name="v0.2.24"></a>
## [v0.2.24](https://github.com/hpcflow/matflow/compare/v0.2.23...v0.2.24) - 2021.10.06


<a name="v0.2.23"></a>
## [v0.2.23](https://github.com/hpcflow/matflow/compare/v0.2.22...v0.2.23) - 2021.10.06


<a name="v0.2.22"></a>
## [v0.2.22](https://github.com/hpcflow/matflow/compare/v0.2.21...v0.2.22) - 2021.08.14


<a name="v0.2.21"></a>
## [v0.2.21](https://github.com/hpcflow/matflow/compare/v0.2.20...v0.2.21) - 2021.06.06


<a name="v0.2.20"></a>
## [v0.2.20](https://github.com/hpcflow/matflow/compare/v0.2.19...v0.2.20) - 2021.05.12


<a name="v0.2.19"></a>
## [v0.2.19](https://github.com/hpcflow/matflow/compare/v0.2.18...v0.2.19) - 2021.04.12


<a name="v0.2.18"></a>
## [v0.2.18](https://github.com/hpcflow/matflow/compare/v0.2.17...v0.2.18) - 2021.04.10


<a name="v0.2.17"></a>
## [v0.2.17](https://github.com/hpcflow/matflow/compare/v0.2.16...v0.2.17) - 2021.02.15


<a name="v0.2.16"></a>
## [v0.2.16](https://github.com/hpcflow/matflow/compare/v0.2.15...v0.2.16) - 2021.02.05


<a name="v0.2.15"></a>
## [v0.2.15](https://github.com/hpcflow/matflow/compare/v0.2.14...v0.2.15) - 2021.01.18


<a name="v0.2.14"></a>
## [v0.2.14](https://github.com/hpcflow/matflow/compare/v0.2.13...v0.2.14) - 2021.01.17


<a name="v0.2.13"></a>
## [v0.2.13](https://github.com/hpcflow/matflow/compare/v0.2.12...v0.2.13) - 2020.12.17


<a name="v0.2.12"></a>
## [v0.2.12](https://github.com/hpcflow/matflow/compare/v0.2.11...v0.2.12) - 2020.12.16


<a name="v0.2.11"></a>
## [v0.2.11](https://github.com/hpcflow/matflow/compare/v0.2.10...v0.2.11) - 2020.09.29


<a name="v0.2.10"></a>
## [v0.2.10](https://github.com/hpcflow/matflow/compare/v0.2.9...v0.2.10) - 2020.09.29


<a name="v0.2.9"></a>
## [v0.2.9](https://github.com/hpcflow/matflow/compare/v0.2.8...v0.2.9) - 2020.09.17


<a name="v0.2.8"></a>
## [v0.2.8](https://github.com/hpcflow/matflow/compare/v0.2.7...v0.2.8) - 2020.09.01


<a name="v0.2.7"></a>
## [v0.2.7](https://github.com/hpcflow/matflow/compare/v0.2.6...v0.2.7) - 2020.08.18


<a name="v0.2.6"></a>
## [v0.2.6](https://github.com/hpcflow/matflow/compare/v0.2.5...v0.2.6) - 2020.07.08


<a name="v0.2.5"></a>
## [v0.2.5](https://github.com/hpcflow/matflow/compare/v0.2.4...v0.2.5) - 2020.06.27


<a name="v0.2.4"></a>
## [v0.2.4](https://github.com/hpcflow/matflow/compare/v0.2.3...v0.2.4) - 2020.06.26


<a name="v0.2.3"></a>
## [v0.2.3](https://github.com/hpcflow/matflow/compare/v0.2.2...v0.2.3) - 2020.06.26


<a name="v0.2.2"></a>
## [v0.2.2](https://github.com/hpcflow/matflow/compare/v0.2.1...v0.2.2) - 2020.06.09


<a name="v0.2.1"></a>
## [v0.2.1](https://github.com/hpcflow/matflow/compare/v0.2.0...v0.2.1) - 2020.06.09


<a name="v0.2.0"></a>
## [v0.2.0](https://github.com/hpcflow/matflow/compare/v0.1.3...v0.2.0) - 2020.06.09


<a name="v0.1.3"></a>
## [v0.1.3](https://github.com/hpcflow/matflow/compare/v0.1.2...v0.1.3) - 2020.05.27


<a name="v0.1.2"></a>
## [v0.1.2](https://github.com/hpcflow/matflow/compare/v0.1.1...v0.1.2) - 2020.05.12


<a name="v0.1.1"></a>
## [v0.1.1](https://github.com/hpcflow/matflow/compare/v0.1.0...v0.1.1) - 2020.05.07


<a name="v0.1.0"></a>
## v0.1.0 - 2020.05.07

