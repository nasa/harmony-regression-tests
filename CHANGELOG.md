# CHANGELOG

The harmony-regression-tests repository does not follow semantic
versioning. Rather than a static releases, this repository contains of a number
of regression tests that are each semi-independent. This CHANGELOG file should be used
to document pull requests to this repository.

## 2026-12-31 ([#355](https://github.com/nasa/harmony-regression-tests/pull/355))

### Added

- Added IMAGENATOR/HOSS to pulling 3rd dimension (0,0), (0,1), (23,23)

## 2026-12-22 ([#360](https://github.com/nasa/harmony-regression-tests/pull/360))

### Changed

- Fix typo of giovanni-averaging-services-adapter in services_tests_config_*.json.
- Add `hybig` to `nisar-py` and `opera-rtc-s1-browse`, `swath-projector` to `imagenator`
  services_tested.txt.

## 2026-12-18 ([#357](https://github.com/nasa/harmony-regression-tests/pull/357))

### Changed

- Updated reference files for SAMBAH and CASPER to match output after concise update.
## 2026-12-21 ([#358](https://github.com/nasa/harmony-regression-tests/pull/358))

### Added

- compositor (v1.0.0): Adds regression tests for MISR DHR natural-color
  RGB and OPERA RTC-S1 dual-polarization RGBA compositing.

## 2026-12-17 ([#353](https://github.com/nasa/harmony-regression-tests/pull/353))

### Changed

- smap-l2-gridder (v1.1.5)
  - Enabled the `smap-l2-gridder` regression tests in production.

## 2026-12-15 ([#356](https://github.com/nasa/harmony-regression-tests/pull/356))

### Changed

- `script/compute-regression-image-tag.sh`: when `SERVICE_IMAGE_TAG_JSON` is
  set, it is used as the map of service names to deployed versions, and the
  Harmony host URL and `SECRET_HARMONY_TOKEN` are no longer required. This
  allows callers that build the map themselves, such as the Harmony deployer,
  to compute the regression image tag without querying Harmony.

## 2026-12-08 ([#354](https://github.com/nasa/harmony-regression-tests/pull/354))

### Changed

- Turned on per-test reporting for all the remaining test suites: test cells
  are tagged with `test` and `raises-exception`, so that all the tests in a
  suite run, and are reported individually, even if one of them fails. Tests
  that are not configured for an environment now print a skip message, and
  headings have been added or renamed so that each test has a unique name.
- Only tagged the test cells, in: casper (v1.2.1),
  giovanni-averaging-service (v1.1.8), giovanni-time-series-adapter (v1.1.9),
  harmony-flow (v0.1.2), harmony (v0.2.3), hoss (v1.1.7), hybig (v0.0.22),
  nsidc-icesat2 (v2.0.6), nsidc-smap (v1.4.7), podaac-l2-subsetter (v1.0.3),
  regridder (v1.3.3), sambah (v1.0.10), swath-projector (v1.1.2),
  trajectory-subsetter (v1.0.3) and variable-subsetter (v0.1.12).
  - casper: the L2 conversion test prints a skip message in production.
  - giovanni-averaging-service: each of the two tests submits its request and
    checks the result in one cell, under the test's heading.
  - giovanni-time-series-adapter: the request and the check of its result are
    a single test.
  - hybig: the polar projection test no longer prints the name of the previous
    test's granule, and the OPERA DSWx empty granule test prints a skip message
    when not configured.
  - nsidc-smap: renamed the "Run Tests" heading to "Single output file tests".
- Test suites that loop over a list of test cases in their configuration now
  run them with `run_test_cases`, from the new `shared_utils/case_runner.py`,
  in a single test cell. `notebook_report.py` reports each test case as a
  separate test, named after the test case, so adding a test case to the
  configuration is enough for it to be tested and reported. All the requests
  are submitted first, so that Harmony runs them in parallel:
  - hga (v1.0.4): one test per test case.
  - net2cog (v0.7.4): one test per collection.
  - nisar-py (v0.0.12): one test per test case. The test cases are keyed by
    test name, which is also added to the job labels. The image now includes
    `shared_utils`.
  - satellite-in-situ-matchup (v1.0.1): one test per observation. The request
    without a bounding box test prints a skip message when not configured.
  - smap-l2-gridder (v1.1.4): one test per collection.
- Split the cells that ran several tests into one test cell per test case:
  - geoloco (v1.0.7): one test per collection (MOD021KM, MOD35_L2, MOD08_D3).
    The results files are removed in a final cell.
  - imagenator (v0.0.8): the MUR25 environment setup is separated from the
    MUR25 analysed_sst test, and the polar reprojection test has its own
    heading.
  - opera-rtc-s1-browse (v0.0.5): the client set up is separated from the test,
    and headings were added.
  - subset-band-name (v0.0.7): each test asserts its own result, replacing the
    final pass/fail cell.

## 2026-12-01 ([#349](https://github.com/nasa/harmony-regression-tests/pull/349))

### Changed

- Updated the README to document choosing the test image and test image tagging.

## 2026-12-01 ([#350](https://github.com/nasa/harmony-regression-tests/pull/350))

### Changed

- Updated the sambah reference hashes for changes introduced by updates in l2ss-py 3.4.0.

## 2026-11-27 ([#348](https://github.com/nasa/harmony-regression-tests/pull/348))

### Added

- Add `test/notebook_report.py` to generate per-test results (`junit.xml`,
  `test_results.json` and `summary.md`) from each executed notebook. Code cells
  tagged `test` are reported as individual tests. Optional `raises-exception` tag
  can be added to allow continued test suite execution after the current cell fails.
- Submit per-test results to ASTRA, when available.
- Add per-test results to the GitHub Actions job summary, and upload
  `junit.xml` and `test_results.json` with the notebook artifact.

### Changed

- harmony-regression (v0.2.3)
  - Tagged the test cells with `test` and `raises-exception`, as an example of
    per-test reporting, so that all harmony-regression tests run, and are
    reported individually, even if one of them fails. Tests that only run in
    non-production environments now print a skip message in production, and
    the single-variable sync requests have their own headings so that they are
    reported as separate tests.

## 2026-11-19 ([#343](https://github.com/nasa/harmony-regression-tests/pull/343))

### Changed

- Adds nbstripout to pre-commit config to prevent cell output from being committed to the repository.
  - Cleans metadata and outputs from harmony-regression, hga, hybig, and sambah (patched versions)
- Updates HOSS regression tests with Ruff timezone changes.

## 2026-11-17 ([#346](https://github.com/nasa/harmony-regression-tests/pull/346))

### Added

- Registered the `satellite-in-situ-matchup` regression tests for the
  Satellite–In Situ Matchup Service (`make-matchup` on `/service-image-tag`).
  Six observations are checked against reference CSVs: four on Earthdata
  Archive MODIS Terra ocean color, PACE OCI and VIIRS SNPP ocean color, and
  two on ORNL DAAC PRISM (BioSCape L2A and PACE-PAX L1B). A request without a
  bounding box must be refused with HTTP 422. Configured for SIT and UAT.
  Each job is labeled with its test (`sism-rtest-<reference file>`). All
  requests are submitted before any is checked, so Harmony runs them in
  parallel, and a failed test does not stop the others.

## 2026-11-19 ([#347](https://github.com/nasa/harmony-regression-tests/pull/347))

### Changed

- Added CASPER regression test for Level 1 data. Level 1 data files are large and need to be subsetted to ensure the test runs in shorter timeframe. Added an additional test section with Level 1 request parameters for the harmony request.

## 2026-11-11 ([#345](https://github.com/nasa/harmony-regression-tests/pull/345))

### Changed

- Updated CASPER test reference files for CASPER updates
- Updated CASPER notebook filename creation

## 2026-11-16 ([#340](https://github.com/nasa/harmony-regression-tests/pull/340))

### Changed

- Added Harmony GDAL Adapter to production test set.

## 2026-11-09 ([#344](https://github.com/nasa/harmony-regression-tests/pull/344))

### Fixed

- Pinned `pandas=2.2.3` in the `subset-band-name` environment to prevent pip from upgrading NumPy to 2.x, which broke `pyhdf`.

## 2026-11-02 ([#341](https://github.com/nasa/harmony-regression-tests/pull/341))

### Added

- Add support to build and publish all Harmony regression test images that can be run in ETQ/ASTRA.
- Add `test/run_astra.sh` to build a suite's image and run it locally to simulate its ASTRA integration.

### Changed

- Incremented the version of all 24 regression test suites to force a rebuild of their Docker images with ASTRA support.

## 2026-10-24 ([#339](https://github.com/nasa/harmony-regression-tests/pull/339))

### Fixed

- Fixed actions to use correct value for harmony-gdal-adapter.

## 2026-10-15 ([#335](https://github.com/nasa/harmony-regression-tests/pull/335))

### Added

- Registered the Harmony GDAL Adapter regression tests which test the rewrite of the Harmony GDAL Adapter against various NISAR granules.

### Changed

- The net2cog regression tests no longer test against NISAR granules.
- The net2cog `verify_cog_crs` function for verifying COG output is correct has been moved to `shared_utils/cog_utils`.

## 2026-10-14 ([#338](https://github.com/nasa/harmony-regression-tests/pull/338))

### Changed

- Pip.Dockerfile
  - updated base image to python-slim:3.14.

- smap-l2-gridder (v1.1.2)
  - updated to use new Pip.Dockerfile and upgraded all python libs.

### Added

- run-local.sh
  - Helper function to run a regression tests' notebook via papermill after activating your local virtual environment.

## 2026-10-14 ([#336](https://github.com/nasa/harmony-regression-tests/pull/336))

### Changed

- net2cog (v0.7.1)
  - Adds test for filename substring matching to ensure every expected variable file was retrieved.

## 2026-10-13 ([#337](https://github.com/nasa/harmony-regression-tests/pull/337))

### Changed

- Enable SIT regression tests in Bamboo and remove giovanni tests from SIT regresssion tests.

## 2026-10-06 ([#329](https://github.com/nasa/harmony-regression-tests/pull/329))

### Added

- Ability to use a pip based Docker file, `pip.Dockerfile` instead of the minimamba (conda) based ones.

### Changed

- smap-l2-gridder (v1.1.1)
  - Built from the new pip-based `test/pip.Dockerfile` (`python:3.12-slim`) instead of micromamba. `environment.yaml` replaced by `requirements.txt`.
- `build-target-image.yml` updated to accept an optional `dockerfile` input (default `Dockerfile`), set per suite from the `build-all-images.yml` matrix.

## 2026-10-07 ([#334](https://github.com/nasa/harmony-regression-tests/pull/334))

### Fixed

- nsidc-smap (v1.4.5)
  - Reverts `landcover_class_fraction_reference.json` to its pre-#297 hash. The
    #297 reference was generated from net2cog 1.3.0 output in which 20,307
    fill pixels in bands 2 and 3 were `-9998.999` (one float32 step above the
    `-9999` nodata value). Current net2cog output has every fill pixel at
    exactly `-9999`, matching the original reference.

## 2026-10-05 ([#330](https://github.com/nasa/harmony-regression-tests/pull/330))

### Changed

- nsidc-smap (v1.4.4)
  - Upgrades service libraries including earthdata-hashdiff to reduce memory usage.

## 2026-10-05 ([#332](https://github.com/nasa/harmony-regression-tests/pull/332))

### Fixed

- Fixed moving of existing tags on test image

## 2026-09-29 ([#328](https://github.com/nasa/harmony-regression-tests/pull/328))

### Changed

- smap-l2-gridder (v1.1.0)
  - smap-l2-gridder regression tests modified to subset by variable before gridding to make the test use less memory.
  - `nc_matches_reference_hash_file`given additional parameter `'cache': False` further reduce memory usage during hash computations.

## 2026-09-25 ([#327](https://github.com/nasa/harmony-regression-tests/pull/327))

### Fixed

- Fixed l2ss-py regression reference files for new l2ss-py on how fill values are handled

## 2026-09-22 ([#326](https://github.com/nasa/harmony-regression-tests/pull/326))

### Fixed

- Fixed dependency in HOSS environment.
- HOSS regression version to 1.1.4

## 2026-09-23 ([#325](https://github.com/nasa/harmony-regression-tests/pull/325))

### Changes

- Update Casper regression test and reference files for recent Casper updates.
- Update Casper to use csv_utils for creating hash and comparing test results.
- Update SAMBAH regression test to reflect csv_utils.py move to shared_utils.

## 2026-09-22 ([#324](https://github.com/nasa/harmony-regression-tests/pull/324))

### Changed

- Enable CSV-conversion test in PROD environment

## 2026-09-18 ([#323](https://github.com/nasa/harmony-regression-tests/pull/323))

### Added

- Add auto-tagging of test image version when test runs successfully.

## 2026-09-16 ([#319](https://github.com/nasa/harmony-regression-tests/pull/319))

### Changes

- Updates HOSS regression test library versions.
- Updates HOSS to ruff 0.16.x ruleset.

## 2026-09-08 ([#321](https://github.com/nasa/harmony-regression-tests/pull/321))

### Changed

- Updated the sambah reference hashes for changes introduced by updates in l2ss-py 3.3.3.

## 2026-08-18 ([#314](https://github.com/nasa/harmony-regression-tests/pull/314))

### Changed

- Updated the swath-projector reference hashes for changes introduced by in library updates in swath-projector 1.5.1.

## 2026-08-13 ([#313](https://github.com/nasa/harmony-regression-tests/pull/313))

### Added

- Added basic GOFF and SME2 test cases to `net2cog` test.

## 2026-08-11 ([#312](https://github.com/nasa/harmony-regression-tests/pull/312))

### Added

- Add regression test image tag validation workflows

## 2026-08-07 ([#311](https://github.com/nasa/harmony-regression-tests/pull/311))

### Changed

- Add harmony-flow to image build and regression test workflows

## 2026-08-05 ([#310](https://github.com/nasa/harmony-regression-tests/pull/310))

### Added

- Added basic GUNW test cases to `net2cog` test.

## 2026-08-03 ([#309](https://github.com/nasa/harmony-regression-tests/pull/309))

### Changed

- Dynamic regression image selection based on deployed service version in Harmony

## 2026-07-30 ([#308](https://github.com/nasa/harmony-regression-tests/pull/308))

### Changed

- Modified reference data for nisar-py regression tests (fixing discrepancy in previous change)

## 2026-07-30 ([#307](https://github.com/nasa/harmony-regression-tests/pull/307))

### Changed

- Modified reference data for nisar-py regression tests to reflect changes to tiling in HyBIG 2.8.2

## 2026-07-21 ([#306](https://github.com/nasa/harmony-regression-tests/pull/306))

- Added a `harmony-flow` regression test for processing OSCAR L4 NRT V2.0 granules

## 2026-07-20 ([#304](https://github.com/nasa/harmony-regression-tests/pull/304/))

### Added

- Added an `imagenator` regression test for GAMSSA (inverted lat convention)
- Added a `HyBIG` regression test for no-op jobs (e.g., OPERA DSWx-S1 empty granules)

## 2026-07-16 ([#303](https://github.com/nasa/harmony-regression-tests/pull/303/))

### Added

- Add `l2ss-py` regression tests.

=======

## 2026-07-15 ([#302](https://github.com/nasa/harmony-regression-tests/pull/302/))

### Changed

- Add email notification to test suite maintainers on test failures in regression test.

## 2026-07-07 ([#299](https://github.com/nasa/harmony-regression-tests/pull/299/))

### Changed

- Update `nsidc-icesat2` tests to use granule_name instead of granule_id.
- Update from ATL24 v1 to v2 in `nsidc-icesat2`.
- Remove ATL12 prod test in `nsidc-icesat2` due to revised granule ingest and removal of existing granule.
- Update `nsidc-smap` tests to use granule_name instead of granule_id.

## 2026-07-07 ([#300](https://github.com/nasa/harmony-regression-tests/pull/300))

### Changed

- Updates notebook-entrypoint.sh to ensure the correct python kernel is used
  when running the docker container tests. Fixes #121

## 2026-06-24 ([#297](https://github.com/nasa/harmony-regression-tests/pull/297))

### Changed

- Update the landcover_class_fraction_reference.json reference file to reflect
  rio-cogeo 7.0.1 package update introduced by the net2cog 1.3.0.

## 2026-06-10 ([#294](https://github.com/nasa/harmony-regression-tests/pull/294))

### Added

- Created a regression test suite for the giovanni-time-series-adapter.

## 2026-05-22 ([#290](https://github.com/nasa/harmony-regression-tests/pull/290))

### Changed

- Updated expected outputs of nisar-py test to reflect changes in nisar-py v0.4.0.

## 2026-05-19 ([#289](https://github.com/nasa/harmony-regression-tests/pull/289))

### Changed

- Updated ATL10 reference granule for `nsidc-icesat2` tests.

## 2026-05-13 ([#275](https://github.com/nasa/harmony-regression-tests/pull/275))

### Added

- Added basic GCOV test cases to `net2cog` test.

### Changed

- Parallelize `net2cog` tests

## 2026-05-12 ([#278](https://github.com/nasa/harmony-regression-tests/pull/278))

### Changed

- Updated nisar-py test to pass in both UAT and production

## 2026-05-08 ([#282](https://github.com/nasa/harmony-regression-tests/pull/282))

### Changed

- Fixes `harmony-regression` regression test.
  - Updates requests to select `harmony/service-example` service.
  - Adds guards to ensure correct responses pulled back from harmony.
  - Removes unused code.
  - Upgrades python and libraries.
  - Replaces deprecated sat-stac with pystac.

## 2026-05-08 ([#283](https://github.com/nasa/harmony-regression-tests/pull/283))

### Changed

- Removes protected endpoints from `harmony` regression test.

## 2026-05-08 ([#286](https://github.com/nasa/harmony-regression-tests/pull/287))

### Changed

- Updated expected outputs of nisar-py test to reflect changes in nisar-py [v0.2.0](https://github.com/ASFHyP3/nisar-py/releases/tag/v0.2.0)

## 2026-05-06 ([#286](https://github.com/nasa/harmony-regression-tests/pull/286))

### Changed

- Updated expected outputs of nisar-py test to reflect HyBIG [v2.7.0](https://github.com/nasa/harmony-browse-image-generator/releases/tag/2.7.0)
  no longer producing all-nan output files

## 2026-04-29 ([#281](https://github.com/nasa/harmony-regression-tests/pull/281))

### Changed

- The `harmony` regression test has been changed to verify harmony's successful
  deployment by verifying expected returns from a selection of endpoints.

## 2026-04-24 ([#277](https://github.com/nasa/harmony-regression-tests/pull/277))

### Changed

- Updated SAMBAH request information and reference files to work with TEMPO V04 files

## 2026-04-24 ([#274](https://github.com/nasa/harmony-regression-tests/pull/274))

### Removed

- Drops the geotiff test case for the nisar-py service.

## 2026-04-21 ([#273](https://github.com/nasa/harmony-regression-tests/pull/273))

### Added

- Updated Imagenator notebook with a MUR25 test
- Added labels to the Harmony requests in the net2cog and Imagenator notebooks

## 2026-04-16 ([#271](https://github.com/nasa/harmony-regression-tests/pull/271))

### Added

- Updated IMAGENATOR reference data to reflect current filtering outputs

## 2026-04-07 ([#269](https://github.com/nasa/harmony-regression-tests/pull/269))

### Added

- Add additional regression test cases for the asf/nisar-py service.
- Add a `save_md5sums` papermill parameter for the asf/nisar-py regression test.

## 2026-04-03

### Changed ([#267](https://github.com/nasa/harmony-regression-tests/pull/267))

- Updated the version for the giovanni averaging service to a valid service version.

## 2026-04-01

### Changed ([#266](https://github.com/nasa/harmony-regression-tests/pull/266))

- Updated the reference csv file for the giovanni averaging service to reflect changes to make time format more consistent.
- Added an assertion to fail giovanni averaging service test suite when no files are available to download.
- Updated the readme to include reference to the wiki page for regression failure points of contact.

## 2026-03-31 ([#264](https://github.com/nasa/harmony-regression-tests/pull/264))

### Changed

- Updates the underlying docker image that the tests run on and increases the patch version on all tests.

## 2026-03-18 ([#262](https://github.com/nasa/harmony-regression-tests/pull/262))

### Changed

- Updated services_tests_config_prod.json to add CASPER

## 2026-03-11 ([#253](https://github.com/nasa/harmony-regression-tests/pull/253))

### Added

- Added regression test for new asf/nisar-py service

## 2026-03-10 ([#258](https://github.com/nasa/harmony-regression-tests/pull/258))

### Changed

- Updated the CASPER reference files to reflect the recent CASPER changes to the output
  filenames.

## 2026-03-02 ([#255](https://github.com/nasa/harmony-regression-tests/pull/255))

### Changed

- Introduced a regression test to validate CASPER functionality within SAMBAH chain.
- Revised reference files to reflect recent l2ss and stitchee updates.

## 2026-01-28 ([#246](https://github.com/nasa/harmony-regression-tests/pull/246))

### Changed

- Removed comments referring to ATL08 segment verification issues in the
  NSIDC-ICESAT2_Regression.ipynb regression test notebook.

## 2026-01-16 ([#241](https://github.com/nasa/harmony-regression-tests/pull/241))

### Changed

- Updated the skipped metadata for HOSS hash file generation. A number of new
  top level metadata variables differed between PROD granules and UAT
  ones. These are demonstrated in the new `README.md` file in the
  `hoss/reference_files` directory.
- HOSS regression tests are given labels for easier identification in the
  Harmony workflow-ui.

## 2026-01-16 ([#243](https://github.com/nasa/harmony-regression-tests/pull/243))

### Added

- Updated reference PNG associated with TEMPO NO2 L2 in HyBIG regression tests.

## 2026-01-16 ([#242](https://github.com/nasa/harmony-regression-tests/pull/242))

### Changed

- Update the SPL3SMA_subset_by_variable_reference.json reference file to reflect
  changes introduced by the net2cog update addressing Snyk security patches.

## 2025-12-17 ([#236](https://github.com/nasa/harmony-regression-tests/pull/236))

### Added

- Created a regression test suite for the giovanni-averaging-service

## 2025-12-09 ([#238](https://github.com/nasa/harmony-regression-tests/pull/238))

### Changed

- Updated dependencies in HyBIG Regression test notebook.
- Modified file list generation behavior to reflect newer harmony-py (1.3.3) convention.
- Added regression test for TEMPO Imagenator-L2 processing.

## 2025-12-03 ([#237](https://github.com/nasa/harmony-regression-tests/pull/237))

### Changed

- Updates the configuration for maskfill's new service image tag value.

## 2025-11-19 ([#231](https://github.com/nasa/harmony-regression-tests/pull/231))

### Changed

- NSIDC's ICESat-2 regression tests are updated to run against V7 collections and granules.

## 2025-11-17 ([#233](https://github.com/nasa/harmony-regression-tests/pull/233))

### Changed

- Updates hoss and nsidc-smap reference files to account for shared root-level dimensions
  introduced by metadata-annotator v.1.6.0 and regidder v1.10.0.
- Add README to nsidc-smap test suite to document required use of `skipped_metadata_attributes` argument when generating JSON reference hash files.

## 2025-11-10 ([#229](https://github.com/nasa/harmony-regression-tests/pull/229))

### Changed

- Updates the HyBIG regression tests to add several new tests, as well as associated reference data.
- Modified the PREFIRE regression test reference data to account for new nodata index behavior implemented in
  [GITC-8020](https://bugs.earthdata.nasa.gov/browse/GITC-8020), part of [HyBIG 2.4.2](https://github.com/nasa/harmony-browse-image-generator/releases/tag/2.4.2)

## 2025-10-15 ([#224](https://github.com/nasa/harmony-regression-tests/pull/224))

### Changed

- Updates regridder SPL4SMAU reference file to account for difference in the naming of phony
  dimensions introduced in metadata-annotator v1.5.0 due to the switch from using the default netcdf4
  engine to h5netcdf.

## 2025-10-10 ([#222](https://github.com/nasa/harmony-regression-tests/pull/222))

### Removed

- `shared_utils/compare.py` was removed as the comparison functions within it
  have been replaced by `earthdata-hashdiff`.

## 2025-10-09 ([#221](https://github.com/nasa/harmony-regression-tests/pull/221))

### Changed

- Updates the `nsidc-smap` and `nsidc-icesat2` regression test to submit requests before processing them, to allow the tests to complete faster.
- Adds shared_utility function `download_file_from_harmony` to download a single file from harmony into a target location.

## 2025-10-07 (([#209](https://github.com/nasa/harmony-regression-tests/pull/209)))

### Added

- Adds production configuration for the `nsidc-smap` regression tests.

## 2025-10-02 ([#219](https://github.com/nasa/harmony-regression-tests/pull/219))

### Changed

- Updates `nsidc-smap` reference files to account for changes to implicit grid computation introduced in harmony-regridding-service v1.8.0. `SPL3SMP_subset_by_kml`, and `SPL4CMDL_reprojection_to_geographic_reference` are the only requests that need an implicit grid and are affected.
- Updates `nsidc-smap` reference file for `SPL3SMP_subset_by_kml` to reflect metadata-annotator v1.4.0 changes to time variable attributes.

## 2025-09-26 ([#217](https://github.com/nasa/harmony-regression-tests/pull/217))

### Changed

- Updates regridder reference files to account for changes to implicit grid
  computation introduced in harmony-regridding-service v1.8.0.

## 2025-09-24 ([#216](https://github.com/nasa/harmony-regression-tests/pull/216))

### Added

- The HGA regression test suite 1.0.0 has been updated to use
  `earthdata-hashdiff` for test comparisons. Tests have also been added for
  when no format is specified, and so a GeoTIFF should be returned, or if a
  netCDF4 format is requested.

## 2025-09-18 ([#214](https://github.com/nasa/harmony-regression-tests/pull/214))

### Removed

- The HGA regression test suite v0.2.0 has been updated to remove tests for
  netCDF4 input files, accounting for updates to HGA v3.0.0.

## 2025-09-16 ([#213](https://github.com/nasa/harmony-regression-tests/pull/213))

### Changed

- Added ATL24_subset_bounding_box_reference.json
- Updated NSIDC-ICESAT2_Regression.ipynb with new ATL24 spatial subsetting test.

## 2025-09-12 ([#211](https://github.com/nasa/harmony-regression-tests/pull/211))

### Changed

- Updates references for nsidc-smap regression tests in response to the changed behavior of harmony-regridding-service v1.6.0, exclusion of unprocessable variables.

## 2025-09-12 ([#210](https://github.com/nasa/harmony-regression-tests/pull/210))

### Removed

- The HGA regression test suite has been removed from production test execution
  as the service is being removed from the production Harmony environment.

### Changed

- Tests to be run within Bamboo for a specific Harmony environment are now
  derived from those listed under the "all" key in either
  `config/services_tests_config_prod.json` for production or
  `config/services_tests_config_uat.json` for UAT or SIT environments.
- `run_notebooks.sh` has also been updated to derive `all_images` from the
  relevant JSON configuration file.

## 2025-08-21 ([#204](https://github.com/nasa/harmony-regression-tests/pull/204))

### Added

- Adds regression tests and support configuration for `nsidc-smap` test suite.

## 2025-08-14 ([#202](https://github.com/nasa/harmony-regression-tests/pull/202))

### Changed

- Updated HOSS reference files to reflect changes for removing temporary attribute annotations
  introduced in metadata-annotator v1.1.0

## 2025-08-14 ([#200](https://github.com/nasa/harmony-regression-tests/pull/200))

### Changed

- Updated regridder reference files to reflect changes made by dropping invalid crs variables in harmony-regression-service v1.5.0.

## 2025-08-12 ([#199](https://github.com/nasa/harmony-regression-tests/pull/199))

### Changed

- The SAMBAH test suite 1.0.0 has been updated to use hashed reference files
  and perform comparisons using `earthdata-hashdiff`.

## 2025-07-29 ([#196](https://github.com/nasa/harmony-regression-tests/pull/196))

### Changed

- Updated `SPL2SMP_reference.json` reference file to reflect changes for preserving 3D variables introduced in smap-l2-gridder v1.0.0

## 2025-07-25 ([#194](https://github.com/nasa/harmony-regression-tests/pull/194))

### Changed

- The Trajectory Subsetter test suite 1.0.0 has been updated to use hashed
  reference files and perform comparisons using `earthdata-hashdiff`.

## 2025-07-23 ([#193](https://github.com/nasa/harmony-regression-tests/pull/193))

### Removed

- Hash generation and comparison functionality has been migrated out of the
  shared utilities for the repository in favour of using
  [earthdata-hashdiff](https://github.com/nasa/earthdata-hashdiff) as installed
  from [PyPI](https://pypi.org/project/earthdata-hashdiff/).

### Changed

- The Swath Projector test suite 1.0.2 has been updated to use `earthdata-hashdiff`.
- The HOSS test suite 1.0.1 has been updated to use `earthdata-hashdiff`.
- The Harmony Regridding service test suite 1.0.1 has been updated to use
  `earthdata-hashdiff`.
- The NSIDC ICESat-2 test suite 1.0.2 has been updated to use `earthdata-hashdiff`.
- The SMAP L2 Gridder test suite 1.0.2 has been updated to use `earthdata-hashdiff`.

## 2025-07-23 ([#187](https://github.com/nasa/harmony-regression-tests/pull/187))

### Added

- Adds regression tests for IMAGENATOR L2 and L3 service chains.

## 2025-07-23 ([#191](https://github.com/nasa/harmony-regression-tests/pull/191))

### Changed

- The HOSS test suite 1.0.0, has been updated to use hashed reference files.

## 2025-07-14 ([#192](https://github.com/nasa/harmony-regression-tests/pull/192))

### Changed

- The Harmony Regridding service test suite 1.0.0, has been updated to use
  hashed reference files.
- The shared utilities have been updated to ignore dimension ordering when
  hashing groups within a netCDF4 or HDF-5 file. (Note, variable dimension
  ordering is still respected by the hashing functions)
- The NSIDC ICESat-2 test suite 1.0.1 has been updated to use the updated
  hashing algorithm relating to group dimension ordering.
- The Swath Projector test suite 1.0.1 has been updated to use the updated
  hashing algorithm relating to group dimension ordering.
- The SMAP L2 Gridder test suite 1.0.1 has been updated to use the updated
  hashing algorithm relating to group dimension ordering.

## 2025-07-02 ([#189](https://github.com/nasa/harmony-regression-tests/pull/189))

### Changed

- The NSIDC ICESat-2 test suite 1.0.0, has been updated to use hashed reference
  files.

## 2025-07-01 ([#188](https://github.com/nasa/harmony-regression-tests/pull/188))

### Changed

- The SMAP L2 Gridder 1.0.0, has been updated to use hashed reference files.

## 2025-07-01 ([#186](https://github.com/nasa/harmony-regression-tests/pull/186))

### Removed

- git lfs usage for cloning the repository has been removed from workflows to
  build Docker images now that git lfs is no longer being used for to host
  reference files.

## 2025-06-25 ([#185](https://github.com/nasa/harmony-regression-tests/pull/185))

### Changed

- HOSS reference updated to reflect metadata-annotator changes to fill values and coordinates
  attributes for SMAP L3 collections.

## 2025-06-25 ([#184](https://github.com/nasa/harmony-regression-tests/pull/184))

### Changed

- HyBIG v2.4.1, reference data updated to reflect changes to JPEG rasterization.

## 2025-06-12 ([#181](https://github.com/nasa/harmony-regression-tests/pull/181))

### Added

- shared_utils functionality to create reference files that contain hash values
  for variables and groups, instead of storing whole netCDF4 or HDF-5 files.
- shared_utils functionality to compare test results to hashed reference files.

### Changed

- Swath Projector v1.0.0, now uses shared utilities and hashed reference files.

## 2025-06-16 ([#182](https://github.com/nasa/harmony-regression-tests/pull/182))

### Added

- Regridding service tests updated with SMAP L3/L4 tests to verify implicit
  grid determination as well as projected dimension resampling.

## 2025-06-11 ([#180](https://github.com/nasa/harmony-regression-tests/pull/180))

### Changed

- net2cog v0.3.1, the `matplotlib` dependency has been changed to allow Micromamba
  to resolve and create the required Python environment.

## 2025-06-10 ([#178](https://github.com/nasa/harmony-regression-tests/pull/178))

### Changed

- Disabled one non-critical HyBIG regression test temporarily to enable release of HyBIG 2.4.0 to production. One test related to JPEG support is failing, but this was accepted and will be fixed in a minor version shortly. One test had its reference data changed to
  reflect new intended behavior.

## 2025-06-09 ([#177](https://github.com/nasa/harmony-regression-tests/pull/177))

### Changed

- The HOSS reference file for SPL3SMP has been updated to reflect the metadata-annotator change
  to the `master_geotransform` attribute of the `EASE2_global_projection_36km` grid_mapping
  variable.

## 2025-06-03 ([#175](https://github.com/nasa/harmony-regression-tests/pull/175))

### Changed

- net2cog, Add SMAP L4 SMLM verification into the Net2Cog Harmony regression tests
  for COG and CRS validation.

## 2025-06-03 ([#174](https://github.com/nasa/harmony-regression-tests/pull/174))

### Changed

- HOSS reference files have been updated for SMAP L3 tests that are now associated with the
  sds/HOSS-HRS-GeoTIFF service chain, including the metadata annotator which changes some of the
  metadata content in the outputs.

## 2025-05-22 ([#169](https://github.com/nasa/harmony-regression-tests/pull/169))

### Changed

- net2cog, HyBIG and opera-rtc-s1-browse reference images have been migrated
  out of `git-lfs` and the CI/CD for building those Docker images has been
  update to not use `git-lfs`.

## 2025-05-12 ([#167](https://github.com/nasa/harmony-regression-tests/pull/167))

### Changed

- ATL16 regridding service reference file updated to reflect corrected missing data handling.

## 2025-05-02 [#165](https://github.com/nasa/harmony-regression-tests/pull/165))

### Changed

- ATL08_subset_by_temporal_range_reference.h5
- NSIDC-ICESAT2_Regression.ipynb, updated with correct granule IDs and temporal test for ATL08

## 2025-04-15 ([#161](https://github.com/nasa/harmony-regression-tests/pull/161))

### Removed

- NetCDF-to-Zarr regression test suite, due to pending service deprecation.
- AWS credentials within Docker images, as they were only used by NetCDF-to-Zarr.
- NetCDF-to-Zarr service invocation in `HarmonyRegression.ipynb`.

### Changed

- Pinned `harmony-py` dependency for Swath Projector and Variable Subsetter test
  suites. Updated utility functions for each to use updated import paths for
  `ProcessingFailedException`.

## 2025-04-09 ([#159](https://github.com/nasa/harmony-regression-tests/pull/159))

- Update reference files in SAMBAH test case to reflect updates to Harmony UAT processing.

## 2025-03-21 ([#156](https://github.com/nasa/harmony-regression-tests/pull/156))

- Update the NSIDC regression test notebook to incorporate the ATL08 test and
  associated reference file now that the bug that affected temporal subsetting
  for segmented collections has been resolved.

## 2025-03-20 ([#155](https://github.com/nasa/harmony-regression-tests/pull/155))

- Update and rename reference files in HOSS test cases to reflect SMAP L3
  maskfill spatial subsetting changes.

## 2025-03-19 ([#151](https://github.com/nasa/harmony-regression-tests/pull/151))

- Upgrade regridder regression tests. Upgrade python libraies. Use shared
  utilities.

## 2025-03-13 ([#153](https://github.com/nasa/harmony-regression-tests/pull/153))

- Fix a bug in subset-band-name band subsetting test case where file
  comparisons were being run when Production testing is disabled.

## 2025-03-12 ([#152](https://github.com/nasa/harmony-regression-tests/pull/152))

- Add SPL3SMP_E, SPL3SMP, and SPL3FTP_E tests to HOSS_Regression.ipynb.

## 2025-03-06 ([#148](https://github.com/nasa/harmony-regression-tests/pull/148))

- Fix service name key missed in [#147](https://github.com/nasa/harmony-regression-tests/pull/147).

## 2025-03-05 ([#147](https://github.com/nasa/harmony-regression-tests/pull/147))

- Clean up `repository_dispatch` and `workflow_dispatch` options to be
  consistent with Harmony's service-image-tags endpoint.
- Adds documentation to clarify how the configuration works for mapping
  triggers to regression tests.

## 2025-03-04 ([#146](https://github.com/nasa/harmony-regression-tests/pull/146))

- Re-enable two ATL10 v006 tests in the nsidc-icesat2 regression notebook, as
  the Trajectory Subsetter now supports ATL10 v006.

## 2025-03-03 ([#145](https://github.com/nasa/harmony-regression-tests/pull/145))

- Fix mismatched service to regression links in config and test workflows.

## 2025-02-28 ([#143](https://github.com/nasa/harmony-regression-tests/pull/143))

- Force sambah image build.

## 2025-02-28 ([#142](https://github.com/nasa/harmony-regression-tests/pull/142))

- Upgrade harmony-py to v1.0.0 for all tests that use the shared utilities.
  These are the nsidc-icesat2, sambah, smap-l2-gridder, subset-band-name and
  trajectory-subsetter tests.
- Bump patch versions of each test.
- Add version.txt to sambah tests.

## 2025-02-28 ([#139](https://github.com/nasa/harmony-regression-tests/pull/139))

- Add missing SAMBAH references to GitHub Actions workflow.

## 2025-02-25 ([#141](https://github.com/nasa/harmony-regression-tests/pull/141))

- Update ATL10 v006 reference files for the NSIDC Trajectory Subsetter
  regression tests.

## 2025-02-19 ([#137](https://github.com/nasa/harmony-regression-tests/pull/137))

- Add configuration for the [SPL2SMP](https://nsidc.org/data/spl2smp/versions/9)
  collection to harmony-smap-l2-gridder.

## 2025-02-12 ([#116](https://github.com/nasa/harmony-regression-tests/pull/116))

- Add tests for SAMBAH service chain.

## 2025-02-12 ([#135](https://github.com/nasa/harmony-regression-tests/pull/135))

- Add band subsetting test case to subset-band-name tests.
- Add Production IDs to geoloco tests.

## 2025-02-05 ([#134](https://github.com/nasa/harmony-regression-tests/pull/134))

- Add configuration for the [SPL2SMA](https://nsidc.org/data/spl2sma/versions/3)
  collection to harmony-smap-l2-gridder.

## 2025-02-04([#131](https://github.com/nasa/harmony-regression-tests/pull/131))

- Update net2cog tests to include single, multiple and all variable test cases.

## 2025-01-31 ([#130](https://github.com/nasa/harmony-regression-tests/pull/130))

- Add tests and configuration for harmony-smap-l2-gridder.

## 2024-12-20([#126](https://github.com/nasa/harmony-regression-tests/pull/126))

- Update configuration to run `opera-rtc-s1-browse` tests on HyBIG deployments.

## 2024-12-19 ([#125](https://github.com/nasa/harmony-regression-tests/pull/125))

- Update HyBIG test images to account for increased color map range (DAS-2280).

## 2024-12-16 ([#122](https://github.com/nasa/harmony-regression-tests/pull/122))([#123](https://github.com/nasa/harmony-regression-tests/pull/123))

- Update HyBIG test images to account for changes in how HyBIG treats 3 and 4
  band input GeoTIFFs.
- Set HyBIG reference images to be tracked by git lfs.
- Update opera-rtc-s1-browse test images to account for changes in HyBIG v2.1.0.

## 2024-11-06 ([#112](https://github.com/nasa/harmony-regression-tests/pull/112))

- Ensure conda packages are installed from conda-forge.

## 2024-10-31 ([#107](https://github.com/nasa/harmony-regression-tests/pull/107))

- Update the net2cog regression test suite to ensure that failures do not
  happen for environments against which the test suite is not configured. Prior
  to this change an undefined variable was causing issues when running the test
  suite against production.

## 2024-10-30 ([#111](https://github.com/nasa/harmony-regression-tests/pull/111))

- Update the swath-projector epsg reference file.

## 2024-10-29 ([#95](https://github.com/nasa/harmony-regression-tests/pull/95))

- Add LAADS DAAC subset-band-name test suite with subsetting EV_250_Aggr500_RefSB
  variable MOD02HKM collection as a starter test.
- Utilize functions from `shared_utils`.

## 2024-10-16 ([#105](https://github.com/nasa/harmony-regression-tests/pull/105))

- Update the HyBIG regression test suite to include a test specifying a variable
  in the request. This will ensure Harmony passes UMM-Var metadata to HyBIG and
  therefore allow HyBIG to use a custom colour map for the generated browse
  imagery.
- The comparisons within the HyBIG regression test suite also now derive their
  CRS and geotransform metadata from the `.aux.xml` file for each browse image.

## 2024-10-11 ([#104](https://github.com/nasa/harmony-regression-tests/pull/104))

- Migrate trajectory-subsetter to use `shared_utils`.
- Separate `shared_utils/utilities.py` into `utilities.py` and `compare.py`
  preventing `xarray` from being a mandatory requirement to use `shared_utils`.
- Update `shared_utils` `README` to mention the github action updates needed
  to use `shared_utils`.
- Remove old `compare_results_to_reference_file` and renames
  `compare_results_to_reference_file_new` -> `compare_results_to_reference_file`.
- Migrate nsidc_icesat2 tests to the new `shared_utils` structure and names.

## 2024-10-11 ([#103](https://github.com/nasa/harmony-regression-tests/pull/103))

- Update the ATL03 and ATL08 reference files in the `nsidc-icesat2` regression
  test notebook to adjust to the DAS-2205 bug fix.
- Update the `shared_utils` function `compare_results_to_reference_file_new`
  to surround comparison assertion with a `try`/`except` so all tests are run
  even when a comparison fails.

## 2024-10-02 ([#99](https://github.com/nasa/harmony-regression-tests/pull/99))

- Add NSIDC ICESat2 Production Regression configuration.
- Update the `shared_utils` function `compare_results_to_reference_file_new`
  to take a new optional argument `identical` which defaults to `True` but if
  set to `False` the Datatree comparison falls back to an `equals` test
  ignoring metadata in its reference file comparisons.

## 2024-09-24 ([#92](https://github.com/nasa/harmony-regression-tests/pull/92))

- Add NSIDC ICESat2 Regression test suite.

- Add `shared_utils` functionality. This directory contains routines that are
  commonly used in regression tests and limits code duplication. To include the
  `shared_utils` directory in your docker container, update the `Makefile` to
  add a shared_utils build arg. E.g. `--build-arg shared_utils=true` and update
  the `.github/workflows/build-all-images.yml` to add a `shared-utils` key of
  "true" (see the nsidc-icesat2-image target in each file).

- Add Git LFS functionality. Large files can be configured to use [Git LFS](https://git-lfs.com/).
  This PR configures the NSIDC reference files `test/nsidc-icesat2/reference_files/*.h5`.

## 2024-08-30 ([#94](https://github.com/nasa/harmony-regression-tests/pull/94))

- Add regression test for net2cog.

## 2024-08-05 ([#86](https://github.com/nasa/harmony-regression-tests/pull/86))

- Add this file to capture changes to the repository.

- Add pre-commit.ci behavior to the repository. This setup ensures consistent
  code style, catches common errors, and maintains file hygiene across the project.

- Update the base image for all regression tests to `mambaorg/micromamba:1.5.8-jammy`.
