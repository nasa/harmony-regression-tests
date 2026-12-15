# Harmony Regression Tests

> [!CAUTION]
> Any local copies of this repository cloned prior to 2025-07-01 will need to
> be recloned following a rewrite of the commit history to remove use of git lfs.

Harmony regression tests run a series of self contained tests to ensure no
regressions occur when portions of harmony are changed.

The regression tests can be run multiple ways.  Locally in Docker against SIT,
UAT and Prod. This is the preferred method of verifying no regressons have
occurred, when the services have been modified.

Alternatively, each test can be run locally in a browser against SIT, UAT, PROD
or localhost (Harmony-In-A-Box). This is a good choice for test development and
verifying service changes do not cause regression failures. Generally you run
locally in the browser against a single service regression test.

## Install Prerequisites

* [Docker](https://www.docker.com/get-started) - to run locally in docker
* [pre-commit](https://pre-commit.com/) - to ensure code formatting. [See below](#pre-commit-hooks).

## Running the Tests in GitHub:

Each test suite can be individually invoked via a GitHub workflow. Navigate to
the [GitHub Actions tab](https://github.com/nasa/harmony-regression-tests/actions)
for this repository. Then select the "Run Jupyter notebook based test suite"
workflow from the lefthand menu. On the right hand side, click the "Run
workflow" dropdown, and select the Harmony environment, the service name, and
optionally a Docker image tag (default `latest`). That should manually trigger
the workflow.

The regression test GitHub actions can also be invoked through different event types
after a Harmony service is successfully deployed in Harmony or after a new version of
the Harmony server is deployed. For each test suite that completes successfully, the
workflow automatically tags the test suite image version with the computed tag
representing the versions of the Harmony services tested.

### Tagging a new test image version with its computed tag

Test images are normally tagged automatically after a service deployment. To
tag a new test image yourself, wait until your changes are merged to `main` and
the new image is published to GHCR. Then trigger the workflow manually with the
new version, (for each environment you wish to tag). The workflow runs the
tests against that image and, if they pass, applies the computed tag:

1. In the [GitHub Actions tab](https://github.com/nasa/harmony-regression-tests/actions),
   select the "Run Jupyter notebook based test suite" workflow.
1. Click the "Run workflow" dropdown.
1. Choose the Harmony environment (`uat` or `prod`) and the service name
   (e.g. `sambah`), and enter the `latest` as the Docker image tag.
1. Click "Run workflow". Repeat for the other environment as needed.

Alternatively, with the [GitHub CLI](https://cli.github.com/) installed:

    $ gh workflow run notebook-test-suite.yml \
        -f harmony-environment=uat -f service-name=sambah -f docker-image-tag=<new version>
    $ gh workflow run notebook-test-suite.yml \
        -f harmony-environment=prod -f service-name=sambah -f docker-image-tag=<new version>

Notes:

1. *The computed tag is only added if the tests pass in that environment.*
1. *The computed tag only moves forward: an existing computed tag will not be
   moved to an older semantic version.*
1. *`service-name` is a Harmony service key, not a suite name. Every suite
   mapped to that key in `config/services_tests_config_<env>.json` is run,
   each using `regression-tests-<suite>:<docker-image-tag>`, so pick a key
   that maps only to the suite whose image you are tagging.*

## Running the Tests Locally

Each test suite is run in a separate Docker container using a temporary Docker image
you must build before running.

From the `./test` directory make all of the regression images with:

    $ make images

*`make -j images` can be used to make the images in parallel (faster), although this may lead to
Docker Desktop instabilities*

### Running in Docker:

    $ cd test
    $ export HARMONY_HOST_URL=<url of Harmony in the target environment>
    $ export EDL_PASSWORD=<your EDL password>
    $ export EDL_USER=<your EDL username>
    $ ./run_notebooks.sh

Outputs can be found in the `tests/output/<image>` directory.

Notes:

1. *All notebooks require variable `EDL_USER` and `EDL_PASSWORD` to
be exported for authentication against earthdata login.*

1. *It's possible to run a selection of notebooks by providing a list of images
   to run after the run_notebooks command.  e.g. `./run_notebooks.sh hga hoss`
   would run the `harmony GDAL adapter` and `HOSS` regression tests.*

1. *`HARMONY_HOST_URL` is the harmony base url for your target
   environment. e.g. `SIT` would be `https://harmony.sit.earthdata.nasa.gov`*

1. *The `run_notebooks.sh` script cannot be used to test against
   Harmony-in-a-Box, i.e. `HARMONY_HOST_URL=http://localhost:3000`, due to
   Docker-in-Docker issues.  To test against a local Harmony instance, the
   notebook should be run manually on a Jupyter notebook server (e.g., in a
   browser).*

For more information on running a local Harmony instance, see the [Harmony
README](https://github.com/nasa/harmony/blob/main/README.md).

### Choosing the test image

By default `run_notebooks.sh` runs `ghcr.io/nasa/regression-tests-<suite>:latest`.
This can be changed in the following ways:

* **Per-suite override:** set `REGRESSION_TESTS_<SUITE>_IMAGE` (suite name
  upper-cased, `-` replaced by `_`) to a full image name, e.g.
  `REGRESSION_TESTS_SAMBAH_IMAGE=ghcr.io/nasa/regression-tests-sambah:1.2.0`.
* **`--use-versions`:** use the tag from the suite's `version.txt` (the
  per-suite override still takes precedence).
* **`--dynamic`:** compute the tag from the suite's `services_tested.txt` and
  the service versions deployed in the target environment, and use that image
  if it exists, falling back to the `version.txt` tag otherwise. Requires
  `SECRET_HARMONY_TOKEN` (a bearer token for the target environment) and only
  supports UAT and production. The per-suite override is ignored in this mode.

To see the computed tag for a suite without running it:

    $ SECRET_HARMONY_TOKEN=<token> ./script/compute-regression-image-tag.sh sambah uat
    $ SECRET_HARMONY_TOKEN=<token> ./script/compute-regression-image-tag.sh sambah prod

UAT and production use separate Earthdata Login systems, so each needs its own
token. The printed tag may not exist in GHCR yet.

To run different environments against different images, run the script once
per environment with its own `HARMONY_HOST_URL` and override. If you run them
concurrently, run each from a separate directory, since outputs are written to
`./output` relative to the current directory.


### Test in a Browser:

To run the tests:

1. Create an isolated python environment for the test you wish to run. You can
use the environment.yml of the test to [create the environment with
conda](https://conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html#creating-an-environment-from-an-environment-yml-file)
or you can create the environment with another virtual env, just ensure all of
the requirement from the environment.yml file are installed. They will create
conda environments named `papermill-<image>`, and you should delete any existing
environment before installing from the environment.yml.

1. Start the jupyter server: `jupyter notebook`.
1. Browse and open the jupyter notebook file for the test. (`<image>_Regression.ipynb`)
1. Update the `harmony_host_url` in the notebook.
1. Run the tests.


## Running the Tests in ASTRA

Setting `ASTRA=true` changes container behavior to integrate with ASTRA.
ASTRA has its own test configuration for each regression test and does not
use anything in this repository to run them. `test/run_astra.sh` lets you
simulate an ASTRA run locally with `docker compose`, so you can test the ASTRA
integration (credential fetching and result reporting) without needing ASTRA
itself. Since the ASTRA reporting image is hosted on Earthdata maven repository,
you need to be on the Earthdata VPN to run the test.

`run_astra.sh` builds the suite's image, then runs it alongside two
`docker compose` services:

- `reporter` — ETQ's `reporting-api` sidecar container. A healthcheck ensures
  `test` doesn't start until it's ready to accept results.
- `test` — the suite's regression image, run with `ASTRA=true` and the
  environment variables below.

Environment variables used by ASTRA local testing:

| Variable | Purpose |
|---|---|
| `ASTRA` | Set to `true` to enable ASTRA-specific credential fetching and result reporting. |
| `ETQ_REPORTING_URL` | URL of the `reporter` service (e.g. `http://reporter:8000`). If unset, `report.py` skips submission. |
| `EDL_SECRETS_ROLE_ARN` | IAM role ARN that `fetch_edl_credentials.py` assumes to read EDL credentials from SSM. |
| `AWS_PROFILE` / `AWS_REGION` | AWS credentials/region used to assume the role above. |
| `HARMONY_HOST_URL` | Same as local runs — the Harmony environment under test. |

### Testing a suite in ASTRA manually

For example, for the `harmony-regression` suite:

    $ cd test
    $ export HARMONY_HOST_URL=https://harmony.uat.earthdata.nasa.gov
    $ export AWS_PROFILE=harmony-sandbox
    $ export EDL_SECRETS_ROLE_ARN=<The IAM role ARN that ASTRA assumes to read EDL credentials from SSM>
    $ ./run_astra.sh harmony-regression

The notebook output will go to the same location as the ./run_notebook.sh output.
`run_astra.sh` tears down the `reporter` and `test` containers automatically
on exit (including Ctrl-C), so there's no separate `docker compose down` step.

## Tag regression test images

Each regression test suite contains a services_tested.txt file that lists the services covered by the test suite. Service names are comma-delimited.

The list of services in this file is used to compute the regression test image tag that identifies the exact set of service versions required by the test suite.

For example, the sambah test suite has the following entry in services_tested.txt:
```
batchee,casper,podaac-concise,podaac-l2-subsetter,stitchee
```
Based on the service image versions currently deployed in PROD:
```
{
  "batchee": "1.5.2",
  "casper": "0.2.0",
  "podaac-concise": "0.11.0",
  "podaac-l2-subsetter": "3.3.2",
  "stitchee": "1.9.0"
}
```
The computed regression test image tag for the sambah test suite is:
```
batchee1.5.2_casper0.2.0_podaac-concise0.11.0_podaac-l2-subsetter3.3.2_stitchee1.9.0
```
This tag uniquely identifies the regression test image that contains the required service versions for that test suite. Service providers is responsible for tagging the regression test image once a new version of their service is deployed and tested with a regression test image or when a new version of the regression test image is built and tested.

### Validate regression image tag workflows

We provide two GitHub Actions workflows to validate that the computed regression test image tags exist for a given Harmony environment and test suite:

- `validate-regression-image-tags.yml` — an automated workflow that validates computed regression image tags that runs daily and send tag validation failure emails to service providers to remind them to update their regression test image tag if it becomes obsolete due to new service versions deployed to Harmony.

- `validate-regression-image-tag-manual.yml` — a manual workflow that can be run in the github Actions UI so maintainers can validate regression test images for all test suites or a specific test suite in a Harmony environment on demand.
This manual workflow exposes a `test-suite` choice input in the workflow dispatch UI. Pick `all` will validate the image tags for all test suites; Pick a specific test suite will run validation for that test suite only.


## Adding a new test suite:

1. Create a subdirectory within `test` that contains a notebook, environment,
   version and supporting files, as described in the next section. For ease, it
   is simplest to use the same string for the subdirectory name and the suite
   name.

1. Add test/services_tested.txt file to document the services tested by the test suite. Service names are comma-delimited.

    The list of services in this file is used to compute the regression test image tag that identifies the exact set of service versions required by the test suite.

    For example, the sambah test suite has the following entry in services_tested.txt:

    ```
    batchee,casper,podaac-concise,podaac-l2-subsetter,stitchee
    ```

1. Update the `test/Makefile` to be able to build a Docker image for the new
   test suite optionally including the shared utility directory:

   ```
   <new-suite-name>-image: Dockerfile <new-suite-name>/environment.yaml
       docker build -t ghcr.io/nasa/regression-tests-<new-suite-name>:latest -f ./[pip.]Dockerfile \
       --build-arg notebook=<new-test-notebook-name> --build-arg sub_dir=<new-suite-subdirectory> \
       [--build-arg shared_utils=true] .
   ```

   *Suites that use a pip `requirements.txt` instead of a conda `environment.yaml` build with `-f ./pip.Dockerfile` (see [Choosing an environment](#choosing-an-environment)).*



1. If you would like to use shared utilities to help ease the coding you can
   add the shared_util build-arg to your docker build command in the Makefile
   (as well as adding it as a key in the `workflow/build-all-images.yml` file).
   When enabed, this argument will include the `tests/shared_utils` directory
   as a sibling directory to your tests.  See the
   `tests/shared_utils/README.md` file for more information.

1. Update the `make images` rule to include building the new image.

   ```
   images: <pre existing rules already listed> <new-suite-name>-image
   ```

1. Update `config/services_tests_config_<env>.json` to associate the new suite name
   with a Harmony service and add it to the `all` list so that it will be run when
   the associated Harmony service or Harmony server is deployed.

1. With theses changes in place, the new test suite should be able to be built and run:
        ```sh
        EDL_USER=[use yours...]
        EDL_PASSWORD=[use yours...]
        HARMONY_HOST_URL=https://harmony.sit.earthdata.nasa.gov  # Or UAT or production
        cd test
        make <new-suite-name>-image
        ./run_notebooks.sh <new-suite-name>
        ```

1. After this, the test suite will need to be integrated with the GitHub workflow
to create a new version of the test image any time the related `version.txt`
file is updated. To do so, simply add a new target to the
[build-all-images.yml](https://github.com/nasa/harmony-regression-tests/blob/main/.github/workflows/build-all-images.yml) workflow in the `.github/workflows` directory:

   ```yaml
   -
     image: <new-suite-name>
     notebook: <new-notebook-name>
     shared-utils: "true"
   ```

1. If your test suite is for a new service. Meaning it has an entry on Harmony's [/service-image-tag](https://harmony.earthdata.nasa.gov/service-image-tag) endpoint you should add it to the:
   ```yaml
   on:
     repository_dispatch:
       types:
         - all
         - batchee
         - your-new-service
   ```
   list in the [notebook-test-suite.yml](https://github.com/nasa/harmony-regression-tests/blob/main/.github/workflows/notebook-test-suite.yml)

1. When a new version of any service covered by a test suite is deployed to Harmony, or when a test suite is updated and a new test image is built, the regression tests must be executed to ensure they pass successfully.

    After a successful run, tag the regression test image in GitHub Container Registry (GHCR) using the computed regression test image tag for the target Harmony environment, enabling CI to automatically select the correct image. Manually dispatching the test workflow with `docker-image-tag` does this for you (see [Tagging a new test image version with its computed tag](#tagging-a-new-test-image-version-with-its-computed-tag)).

    If no matching tagged image is found at runtime, the image specified in `version.txt` will be used as a fallback. Test suite maintainers will get email notifications when a computed regression test image tag is missing in a Harmony environment.

1. If you want to manually trigger the test image validation for your test suite on GitHub, add your test suite name to the list of the [validate-regression-image-tag-manual.yml](https://github.com/nasa/harmony-regression-tests/blob/main/.github/workflows/validate-regression-image-tag-manual.yml):
   ```yaml
   on:
     workflow_dispatch:
       test-suite:
       description: "Select the regression test suite to validate"
         required: true
         type: choice
         options:
           - all
           - casper
           - your-test-suite
   ```

1. If you want to manually trigger regression tests for your service on GitHub, add your service name to the list of the [notebook-test-suite.yml](https://github.com/nasa/harmony-regression-tests/blob/main/.github/workflows/notebook-test-suite.yml):
   ```yaml
   on:
     workflow_dispatch:
       service-name:
         options:
           - all
           - batchee
           - your-new-service
   ```

1. Provide the Harmony team with an email address and Slack user that can be contacted if your test suite fails during an automated run either in GitHub or Bamboo. This can be added to the wiki page here: https://wiki.earthdata.nasa.gov/spaces/HARMONY/pages/474940034/Harmony+Regression+Tests+Points+of+Contact. Please also update this wiki page if either of these pieces of information need to be changed

## Test suite contents:

This section of the README describes the files that are expected in every test
suite subdirectory.

For example, in the `swath-projector` directory we have

```
├── reference_files
├── SwathProjector_Regression.ipynb
├── environment.yaml
├── utilities.py
└── version.txt
```

* `reference_files` contains golden template files for expected outputs of
  `tests`. Please see [further instructions on reference files](#reference-files).
* `SwathProjector_Regression.ipynb` is the regression test Jupyter notebook
  itself, running tests in cells. A test suite fails when a Jupyter notebook
  cell returns an error from the execution. Each regression test is designed to
  trigger this failure state for failed tests by asserting whether the output
  matches expectations.
* `environment.yaml` defines the conda environment and packages present in it.
  The Docker image for each test suite will use the appropriate environment
  file to define the conda environment the Jupyter notebook is executed within
  during regression testing.
* `utilities.py` is a file containing lower level helper functions. Usually,
  these helper functions have been removed from the notebook itself in order to
  simplify the appearance of the notebook and make it easier to understand upon
  test failures.
* `version.txt` contains a semantic version number for the latest version of
  the regression tests. This will be iterated either as new tests are added, or
  as the test outputs are updated. Changing this file in a PR, and then merging
  that PR to the `main` branch will trigger the publication of a new version of
  that regression test Docker image.

### Choosing an environment

Each suite defines its Python environment either via pip in a requirements.txt
file or via conda via an environment.yaml file. Use pip if all your
dependencies are on PyPI and your test python version is flexible, currently
using python:3.12-slim; use conda if you need conda-forge packages (e.g. GDAL)
or need to specify your python version explicitly.

|                        | conda                          | pip                                               |
|------------------------|--------------------------------|---------------------------------------------------|
| Dependency file        | `environment.yaml`             | `requirements.txt` (pinned versions)              |
| Dockerfile             | `test/Dockerfile` (micromamba) | `test/pip.Dockerfile` (`python:3.12-slim` + `uv`) |
| `test/Makefile` target | `-f ./Dockerfile`              | `-f ./pip.Dockerfile`                             |
| `build-all-images.yml` | nothing extra                  | `dockerfile: "pip.Dockerfile"`                    |
| Example suite          | `test/hoss`                    | `test/smap-l2-gridder`                            |

Either way the environment must include `papermill` and `ipykernel`. A conda
environment must be named `papermill-<suite>`:

```yaml
name: papermill-<suite>
channels:
  - conda-forge
  - nodefaults
dependencies:
  - python=3.12
  - papermill
  - ipykernel
  - netcdf4
  - pip:
    - harmony-py
    - earthdata-hashdiff
```

## Per-test results

After papermill has run a notebook, `test/notebook_report.py` reads the
executed notebook and reports each test in it individually. The following files
are written next to `Results.ipynb` in `test/output/<suite>`:

* `junit.xml` - a JUnit XML report, which can be read by most CI tools.
* `test_results.json` - per-test results, submitted to ASTRA by `report.py`.
* `summary.md` - a Markdown table, added to the GitHub Actions job summary.

A summary is also printed at the end of each test suite's log:

```
harmony-regression test results: 8 passed, 1 failed
  PASSED   Sample OGC Coverages Sync Request - Bounding Box and Temporal Subsetting with Reformatting
  ...
  FAILED   Cancel Async Requests - AssertionError: Job was not canceled properly.
  PASSED   PODAAC L2 Subsetter (Sync)
  PASSED   PODAAC L2 Subsetter (Async)
  PASSED   harmony/download service
```

To report tests individually, tag each test cell in the notebook with both
`test` and `raises-exception` (in Jupyter: View > Right Sidebar > Show Notebook
Tools > Common Tools > Cell Tags):

* `test` marks the cell as a test. The test is named after the nearest
  preceding markdown heading.
* `raises-exception` allows papermill to continue running the remaining tests
  after a test fails. The test suite still fails if any test fails.

Cells that are not tagged are treated as setup. Do not tag setup cells (imports,
client creation, environment configuration) with `raises-exception`, so that a
setup failure stops the notebook. The failing setup cell is reported as a
failed test and the tests that were not run are reported as "not run".

A test cell is reported as skipped if it completes without an error and prints
a message containing "skip" or "not configured", e.g.,
`print('Skipping - harmony/service-example is not configured for production.')`.

The test cells in all the test suites are tagged. When adding a test to a
notebook, put it in its own cell under its own markdown heading, and tag the
cell with `test` and `raises-exception`. Each test cell should print a skip
message when the test is not configured for the current environment, rather
than printing nothing.

A cell that loops over several test cases is reported as a single test. To
report each case individually, while keeping the test configuration as the
only place that test cases are listed, run the test cases with
`run_test_cases` from `test/shared_utils/case_runner.py` in a single tagged
test cell:

```python
import sys

sys.path.append('../shared_utils')
from case_runner import run_test_cases


def run_test(test_name):
    # Check the result of one test case, raising an exception if it fails.
    ...


run_test_cases(test_cases, run_test)
```

`run_test_cases` calls `run_test` with the name of each test case. All the test
cases are run, even if some of them fail, and the cell fails at the end if any
of them failed. Each test case is reported as a separate test, named after the
test case, so adding a test case to the configuration is enough for it to be
tested and reported. A test case is reported as skipped if it prints a skip
message. To have Harmony run the requests in parallel, submit all of them in a
setup cell first, and wait for each job in `run_test` (see, e.g.,
`test/hga/HGA_Regression.ipynb`). The suite's image must include the
`shared_utils` directory (see `test/shared_utils/README.md`).

Notebooks without any `test` tagged cells are reported as a single test, which
is the previous behaviour. See `test/harmony-regression/HarmonyRegression.ipynb`
for an example of a notebook with tagged test cells.

## Reference files

> [!IMPORTANT]
> Previously, git lfs was used to host large reference files. With an increased
> number of large files, we exceeded budget limits within the NASA GitHub
> organisation for egress of git lfs hosted data within a single month.

**All reference files should be as small as possible.** There are two options
for hosting reference files within the git repository:

1) Files that are small (≲ 1 MB) can be hosted directly in a `reference_data`
   subdirectory for the tests. This is also the method, currently, for hosting
   reference files that cannot be opened with `xarray`.
2) For larger files, or files that can be opened with `xarray` (netCDF4, HDF-5),
   it is **strongly** preferred that files make use of shared functionality that
   will  generate smaller reference files by hashing the group and variable
   information for a file that can be parsed with `xarray`. The produced file is
   a JSON mapping of group and variable paths to a hash value. Information that
   is accounted for in the hash value:

* Metadata attributes, excluding those with timestamps that will vary with
  test execution time.
* Dimensions of the variable or group.
* (Variables) Array values and shape.

Hashed reference files can be produced with the functionality in
`earthdata-hashdiff`, installed via `pip install earthdata-hashdiff`:

```
from earthdata_hashdiff import create_nc4_hash_file

create_nc4_hash_file(
    '/path/to/netCDF4/or/HDF5/file.nc4',
    '/path/to/JSON/output/location.json',
)
```

The code above requires `xarray`, `netCDF4` and `numpy` in your local Python
environment. There is an equivalent `create_h5_hash_file`, which both use
`xarray` to read the input file.

### Hash reference file workflow:

* `pip install earthdata-hashdiff` to get functions for creating a JSON file
  containing hashes of variables and groups.
* While developing a test notebook, execute the Harmony requests to retrieve an
  output file from Harmony.
* Manually inspect the output file to ensure it is correct and can be used as
  the basis for a long-term reference file.
* Use `create_nc4_hash_file` or `create_h5_hash_file`, as shown above, to
  generate a JSON file containing the mapping from group and variable names to
  a SHA256 hash.
* Commit the JSON file containing the hashes to the repository along with the
  notebook. **Do not commit the original output files.**
* Save the original request output files in AWS S3, in the UAT Harmony account
  to allow for direct comparison if tests start to fail. The current location
  to host files is the `harmony-uat-regression-tests` bucket. This bucket is
  subdivided by test suite, so under the relevant test suite create a
  `reference_files` folder, and then a further subdirectory for the semantic
  version number. For example, reference files for version 1.0.0 of the
  SMAP L2 Gridder would be in the `smap-l2-gridder/reference_files/1.0.0`
  folder in S3.
* Within your test notebook use the `nc4_matches_reference_hash_file` or
  `h5_matches_reference_hash_file` function from `earthdata-hashdiff`, as
  appropriate, to generate hashes from test output at runtime, and compare
  those hashes to the corresponding reference file.

### Versioning

The regression test notebooks try to follow semantic versioning:

```
major.minor.patch
```

Every time a regression test suite is updated, the version number in the
`version.txt` file for that suite should be iterated by the appropriate type of
version increment. This will likely occur for one of three reasons:

* Adding, updating or removing tests within the notebook (or associated utility
  functionality).
* Adding or updating Python dependencies in the `environment.yaml` (or
  `requirements.txt`) file for the test suite.
* Updating the overall Docker image for all test suites, in which case all
  suites should have their `version.txt` incremented.

Generally:

* A major version will break one or more test suites when run against previous
  versions of a service. This usually occurs when a test suite is updated to
  account for breaking changes in the service itself.
* A minor version will add or remove tests from a notebook, but the notebook
  will still run against existing versions of the service.
* A patch version updates existing tests only.

The CI/CD pipeline for this repository will release a new Docker image for a
test suite to
[ghcr.io](https://github.com/orgs/nasa/packages?repo_name=harmony-regression-tests)
whenever a change in the relevant `version.txt` file is merged to the main
branch.

To use these changes in the overall Harmony CI/CD pipeline in Bamboo, the
environment variables for the appropriate regression test deployment
environment (SIT, UAT or production) should also be updated.

Note - the manual update step for Bamboo environment variables is brittle, and
improvements are being considered to make the choice of regression test image
version more automated.

## μmamba (micromamba)

To increase runtime efficiency, the build relies on
[micromamba](https://mamba.readthedocs.io/en/latest/user_guide/micromamba.html).
Micromamba and mamba are meant to be drop in replacements for miniconda and
conda. The fast solving allows us to skip creating a conda-lock file, and the
dependency management is entirely defined by the `environment.yaml` file.
Suites using a `requirements.txt` are built from `pip.Dockerfile` with `uv pip` instead (see above for instructions).

Test notebooks should not rely on other forms of dependency management or expect user input.
They _should_ utilize the `harmony_host_url` global variable to communicate with Harmony
or to determine the Harmony environment. This variable is set by `papermill` - see the
`Harmony.ipynb` for how to make use of this variable. More information can be found
in the [papermill](https://papermill.readthedocs.io/en/latest/usage-parameterize.html)
documentation on setting parameters.

New test suites must be added to the `Makefile`. A new `name-image` target (where name is the name of
the test suite) should be added (see the `harmony-image` example), and the new image target
should be added as a dependency of the `images` target. The docker image should have a name like
`ghcr.io/nasa/regression-tests-<base_name>`, where `base_name` is the name of the test suite.


To build the test images on github, add a new matrix target that includes the
image base name and notbook name to the list of targets in the
`.github/workflows/build-all-images.yml` file.

The `run_notebooks.sh` file can be used as described above to run the test suite. Notebooks are
expected to exit with a non-zero exit code on failure when run from `papermill`.

## pre-commit hooks:

This repository uses [pre-commit](https://pre-commit.com/) to enable pre-commit
checking the repository for some coding standard best practices. These include:

* Removing trailing whitespaces.
* Removing blank lines at the end of a file.
* Ensure JSON files have valid formats.
* [ruff](https://github.com/astral-sh/ruff) Python linting checks.
* [black](https://black.readthedocs.io/en/stable/index.html) Python code
  formatting checks.

To enable these checks:

```bash
# Install pre-commit Python package:
pip install pre-commit

# Install the git hook scripts:
pre-commit install
```


If you have installed the hooks locally, when you commit your changes the hook
will validate your changes before actually committing to your repository. If
there are failures you will have to opportunity to fix them and add them to
your commit.

[pre-commit.ci](pre-commit.ci) is configured such that these same hooks will be
automatically run for every pull request. Because of this, it is highly
recommended that you also do this locally, since failures will prevent your PR
from being merged.
