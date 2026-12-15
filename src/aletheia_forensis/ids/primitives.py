"""Content-addressed primitives reconstructed from Subsystem 1b, payload 35.

The supported public identifier format is blake3:<64 lowercase hex>.
No unprefixed compatibility alias is introduced without a contract decision.
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterable, Tuple
import os

import blake3

from aletheia_forensis.util.canonical_json import canonical_json_bytes

BLAKE3_PREFIX = "blake3:"


def blake3_id(data: bytes) -> str:
    return f"{BLAKE3_PREFIX}{blake3.blake3(data).hexdigest()}"


def compute_file_id(path: Path, *, chunk_size: int = 1024 * 1024) -> Tuple[str, int]:
    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")
    digest = blake3.blake3()
    size = 0
    with Path(path).open("rb") as source:
        while chunk := source.read(chunk_size):
            size += len(chunk)
            digest.update(chunk)
    return f"{BLAKE3_PREFIX}{digest.hexdigest()}", size


def _domain_id(domain: bytes, value: Any) -> str:
    return blake3_id(domain + b"\n" + canonical_json_bytes(value) + b"\n")


def compute_policy_snapshot_id(policy_obj: Any) -> str:
    return _domain_id(b"PolicySnapshot:v1", policy_obj)


def compute_extractor_config_hash(config_obj: Any) -> str:
    return _domain_id(b"ExtractorConfig:v1", config_obj)


def compute_executable_binary_hash(
    exe_path: Path, *, chunk_size: int = 1024 * 1024
) -> str:
    return compute_file_id(exe_path, chunk_size=chunk_size)[0]


@dataclass(frozen=True)
class ManifestFileEntry:
    path: str
    hash: str


def compute_extractor_manifest(root: Path, files: Iterable[Path]) -> dict:
    root = Path(root).resolve()
    entries = []
    for file_path in files:
        resolved = Path(file_path).resolve()
        relative = resolved.relative_to(root).as_posix()
        file_id, _ = compute_file_id(resolved)
        entries.append(ManifestFileEntry(path=relative, hash=file_id))
    entries.sort(key=lambda entry: entry.path)
    if len({entry.path for entry in entries}) != len(entries):
        raise ValueError("duplicate manifest file path")
    return {"files": [{"path": e.path, "hash": e.hash} for e in entries]}


def compute_extractor_manifest_binary_hash(manifest_obj: Any) -> str:
    return _domain_id(b"ExtractorManifest:v1", manifest_obj)


def list_repo_files(
    root: Path, *, include_suffixes: Tuple[str, ...] = (".py",)
) -> list[Path]:
    root = Path(root).resolve()
    output = []
    for directory, dirnames, filenames in os.walk(root):
        dirnames.sort()
        filenames.sort()
        for filename in filenames:
            path = Path(directory) / filename
            if include_suffixes and path.suffix not in include_suffixes:
                continue
            output.append(path)
    output.sort(key=lambda path: path.resolve().relative_to(root).as_posix())
    return output
