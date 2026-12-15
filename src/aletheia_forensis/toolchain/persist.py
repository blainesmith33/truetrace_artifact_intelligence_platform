from pathlib import Path
import json
from aletheia_forensis.util.canonical_json import canonical_json_bytes
from aletheia_forensis.ids.primitives import compute_toolchain_manifest_id
from aletheia_forensis.toolchain.build import toolchain_manifest_core_for_id
from aletheia_forensis.toolchain.validate import validate_toolchain_manifest_strict
from aletheia_forensis.storage.atomic import atomic_write_bytes
from aletheia_forensis.storage.locks import file_lock

class ToolchainManifestPersistError(RuntimeError):
    code = "TOOLCHAIN_MANIFEST_PERSIST_ERROR"

def _core(record):
    validate_toolchain_manifest_strict(record)
    core = toolchain_manifest_core_for_id(policy_snapshot_id=record["policy_snapshot_id"], platform_fp=record["platform_fingerprint"], tools=record["tools"], schema_version=record["schema_version"])
    if compute_toolchain_manifest_id(core) != record["toolchain_manifest_id"]:
        raise ToolchainManifestPersistError("Manifest identity mismatch")
    if record["tools"] != core["tools"]:
        raise ToolchainManifestPersistError("Noncanonical tool ordering")
    return canonical_json_bytes(core)

def persist_toolchain_manifest(*, root_evidence_dir, toolchain_manifest):
    core = _core(toolchain_manifest)
    path = Path(root_evidence_dir) / "objects" / "blake3" / (toolchain_manifest["toolchain_manifest_id"] + ".json")
    path.parent.mkdir(parents=True, exist_ok=True)
    with file_lock(path.with_suffix(".json.lock")):
        if path.exists():
            try:
                raw = path.read_bytes()
                existing = json.loads(raw)
                if _core(existing) != core or raw != canonical_json_bytes(existing):
                    raise ToolchainManifestPersistError("Existing manifest mismatch")
            except (ValueError, KeyError, TypeError) as exc:
                raise ToolchainManifestPersistError("Invalid existing manifest") from exc
            return path
        atomic_write_bytes(path, canonical_json_bytes(toolchain_manifest))
    return path
