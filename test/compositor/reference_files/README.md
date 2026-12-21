# Compositor reference files

Generate the JSON references from manually validated Harmony UAT outputs using
`earthdata-hashdiff` and `create_nc4_hash_file`. The regression notebook uses
`nc4_matches_reference_hash_file` with the default metadata handling.

- `opera_rgba_reference.json`: `OPERA_L2_RTC-S1_T035-073251-IW2_20240512T020817Z_20240512T122756Z_S1A_30_v1.0_rgba.nc`
- `misr_dhr_reference.json`: `MISR_AM1_CGLS_SEP_2022_F06_0032_composited.nc`

Store the original NetCDF files in
`s3://harmony-uat-regression-tests/compositor/reference_files/1.0.0/`
and commit only the generated JSON references. See the repository README's
[hash reference file workflow](../../../README.md#hash-reference-file-workflow).
