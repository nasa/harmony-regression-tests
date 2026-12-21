from __future__ import annotations

import hashlib
import json
from pathlib import Path

import h5py
import numpy as np

SKIPPED_ATTRIBUTES = {
    "history",
    "history_json",
    # netCDF/HDF5 storage internals rather than logical science metadata
    "DIMENSION_LIST",
    "REFERENCE_LIST",
    "CLASS",
    "NAME",
}


def _canonicalize(value):
    if isinstance(value, bytes):
        return value.decode("utf-8", "replace")
    if isinstance(value, h5py.Reference):
        return bool(value)
    if isinstance(value, np.ndarray):
        return _canonicalize(value.tolist())
    if isinstance(value, np.generic):
        return _canonicalize(value.item())
    if isinstance(value, (list, tuple)):
        return [_canonicalize(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonicalize(value[key]) for key in sorted(value)}
    if value is None or isinstance(value, (str, int, float, bool)):
        return value
    return str(value)


def _attributes(obj):
    return {
        str(name): _canonicalize(obj.attrs[name])
        for name in sorted(obj.attrs)
        if str(name) not in SKIPPED_ATTRIBUTES
    }


def _update_hash(hasher, value):
    payload = json.dumps(
        value,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
        allow_nan=True,
    ).encode("utf-8")
    hasher.update(payload)


def _dataset_hash(dataset):
    hasher = hashlib.sha256()
    _update_hash(
        hasher,
        {
            "kind": "dataset",
            "shape": list(dataset.shape),
            "dtype": str(dataset.dtype),
            "attrs": _attributes(dataset),
        },
    )

    if dataset.size:
        values = dataset[...]
        if values.dtype.kind == "O":
            _update_hash(hasher, _canonicalize(values))
        else:
            hasher.update(np.ascontiguousarray(values).tobytes())

    return hasher.hexdigest()


def _group_hash(group):
    hasher = hashlib.sha256()
    _update_hash(
        hasher,
        {
            "kind": "group",
            "attrs": _attributes(group),
            "members": sorted(group.keys()),
        },
    )
    return hasher.hexdigest()


def create_reference_hashes(input_file):
    result = {}
    with h5py.File(input_file, "r") as file_handle:

        def visit(group, group_path="/"):
            result[group_path] = _group_hash(group)
            for name in sorted(group.keys()):
                obj = group[name]
                path = (
                    f"/{name}"
                    if group_path == "/"
                    else f"{group_path.rstrip('/')}/{name}"
                )
                if isinstance(obj, h5py.Group):
                    visit(obj, path)
                elif isinstance(obj, h5py.Dataset):
                    result[path] = _dataset_hash(obj)

        visit(file_handle)
    return result


def matches_reference_hash_file(input_file, reference_file):
    reference = json.loads(Path(reference_file).read_text())
    actual = create_reference_hashes(input_file)
    return actual == reference
