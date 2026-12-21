# Compositor reference files

These JSON files contain compact SHA-256 reference hashes derived from validated Harmony UAT Compositor outputs.

Baselines:

- `opera_rgba_reference.json`: `OPERA_L2_RTC-S1_T035-073251-IW2_20240512T020817Z_20240512T122756Z_S1A_30_v1.0_rgba.nc`
- `misr_dhr_reference.json`: `MISR_AM1_CGLS_SEP_2022_F06_0032_composited.nc`

The hashes cover HDF5/netCDF groups, datasets, shapes, dtypes, logical metadata, and array values. Volatile history attributes and HDF5 dimension-scale internals are excluded. The original validated output files should be retained outside GitHub (for example in the Harmony UAT regression-test S3 bucket) for troubleshooting.
