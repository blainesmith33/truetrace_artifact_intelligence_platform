from pathlib import Path
from aletheia_forensis.core.ids import make_file_id, make_policy_snapshot_id
from aletheia_forensis.core.extractors import build_extractor_provenance

def main():
    test_file = Path(__file__)
    print("file_id:", make_file_id(test_file))

    policy = {
        "policy_snapshot_version": "1.0",
        "expected_probes": [],
        "notes": "smoke test",
    }
    print("policy_snapshot_id:", make_policy_snapshot_id(policy))

    ffprobe = Path("/usr/bin/ffprobe")
    if ffprobe.exists():
        prov = build_extractor_provenance(
            extractor_id="ffprobe",
            binary_path=ffprobe,
            config={"args": ["-v", "error", "-of", "json"]},
            determinism_claim="deterministic",
            version_args=["-version"],
        )
        print("ffprobe binary_hash:", prov.binary_hash)
        print("ffprobe config_hash:", prov.config_hash)
        print("ffprobe version:", prov.version)
    else:
        print("ffprobe not found at /usr/bin/ffprobe (ok for now).")

if __name__ == "__main__":
    main()

existing