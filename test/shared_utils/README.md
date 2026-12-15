## This directory contains common utility functions that can be shared across regression tests.

## Include the build arg on the Makefile for your tests

This directory can be included in your test suite by adding a build-arg to the docker build command in the Makefile.

```sh
nsidc-icesat2-image: Dockerfile nsidc-icesat2/environment.yaml
	docker build -t ghcr.io/nasa/regression-tests-nsidc-icesat2:latest -f ./Dockerfile \
	--build-arg notebook=NSIDC-ICESAT2_Regression.ipynb --build-arg sub_dir=nsidc-icesat2 --build-arg shared_utils=true .
```

Doing this will cause this directory and all its files to be included at `/workdir/shared_utils` in your container when you are working locally.

## Update GitHub workflows to include the build arg for your tests.

To include the shared_utils directory on the regression image built by GitHub you add a `shared_utils` key to the service matrix under your service like was done for the trajectory subsetter in the `.github/workflows/build-all-images.yml` file.

```yml
          -
            image: "trajectory-subsetter"
            notebook: "TrajectorySubsetter_Regression.ipynb"
            shared-utils: "true"

```

## Include the necessary python packages in your test's environment.yaml

The test environment can be built using either conda or pip. Conda based test images use the `test/Dockerfile` and an environment.yaml, while pip-based test images use the equivalent `test/pip.Dockerfile` and a requirements.txt file. If you are using routines from the shared_utils you will need to also update your test's `environment.yaml` (or `requirements.txt`) to include the libraries that are imported in the shared modules. That means `harmony-py` to use routines from utilities.py. As always you should look in the files to see if there are new requirements.  Note: the harmony-py library must be >= 1.0.0 to use the shared-utilities.

For example the pip requirements in the nsidc_icesat2 environment file :
```
name: papermill-nsidc-icesat2
channels:
  - conda-forge
dependencies:
  - python=3.13
  - netCDF4
  - notebook=7.4.0
  - numpy
  - papermill
  - pip
  - pip:
    - harmony-py==1.8.0
    - xarray==2026.9.0
```

## Using the shared utility routines

To use routines from the `shared_utils` dir you need to add the `../shared_utils` directory to the Python module search path using `sys.path.append()` so that the modules will be found.

```python
## Import shared utility routines:
import sys

sys.path.append('../shared_utils')
from utilities import (
    print_error,
    print_success,
    submit_and_download,
)

print_success('yay! you imported the functions.')
```

## Reporting test cases individually

`case_runner.py` provides `run_test_cases`, which runs each test case in a
regression test's configuration from a single notebook cell, and reports each
test case as a separate test (see "Per-test results" in the top-level
`README.md`). It only uses the Python standard library and IPython, so it does
not add any requirements to a test suite.

```python
import sys

sys.path.append('../shared_utils')
from case_runner import run_test_cases

run_test_cases(test_cases, run_test)
```

## Adding shared utility routines

If you find that your utilties are useful for other regression tests, it can be helpful to add them to the shared utils.  Routines that do not require specific python libraries beyond `harmony-py` can go into the main `utilities.py`. Routines that require specific python imports should be isolated to separate files so that libraries that don't use or need those libraries can continue to use the shared_utilities without having to add those packages to their python run environments.
