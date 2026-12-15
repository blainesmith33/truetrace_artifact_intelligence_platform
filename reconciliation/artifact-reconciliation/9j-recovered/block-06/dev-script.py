from aletheia_forensis.toolchain.build import build_toolchain_manifest
from aletheia_forensis.toolchain.persist import persist_toolchain_manifest
m = build_toolchain_manifest()
print(persist_toolchain_manifest(m, repo_root=".")["toolchain_manifest_id"])
