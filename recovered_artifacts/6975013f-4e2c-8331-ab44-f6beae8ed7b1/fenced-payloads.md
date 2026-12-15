# Historical fenced payloads — 1a

Source: `TrueTrace/1a. Evidence & Fingerprinting Engine_6975013f-4e2c-8331-ab44-f6beae8ed7b1.md`

Source blob: `0ba15da869f2d8f21ef7214e49e5b45715e8eec7`

All paired triple-backtick blocks in source order, including examples, commands, code and terminal output. No claim of execution or correctness.

## Source lines 859–864 (json)

```json
"codec_name": {
  "raw": "H264",
  "normalized": "h264"
}
```

## Source lines 890–895 (json)

```json
"frame_count": null        ❌ forbidden
"frame_count": 0           ❌ forbidden
// Correct:
"confidence_flags": ["GAP_NO_FRAMECOUNT"]
```

## Source lines 919–942 (json)

```json
{
  "tool": "ffprobe",
  "tool_version": "7.1.0",
  "binary_hash": "blake3:…", 
  "arguments": [
    "-v", "error",
    "-print_format", "json",
    "-show_format",
    "-show_streams",
    "-show_chapters",
    "<INPUT>"
  ],
  "environment": {
    "LC_ALL": "C",
    "TZ": "UTC"
  },
  "policy": {
    "mode": "fast",
    "normalization_version": "1.0",
    "decode_policy": "no_hwaccel"
  }
}
```

## Source lines 1016–1018 (untyped)

```
decode_policy_id = "swdecode_yuv420p_lanczos_v1"
```

## Source lines 1031–1051 (json)

```json
{
  "evidence_version": "1.0",
  "normalization_version": "1.0",
  "policy_version": "1.0",
  "content_id": { ... },
  "observations": [
    {
      "command_signatures": [
        {
          "hash": "blake3:…",
          "command_json": { … }
        }
      ],
      "normalized_fields": { … },
      "raw_fields": { … },
      "confidence_flags": [ … ]
    }
  ]
}
```

## Source lines 1106–1112 (untyped)

```
aletheia-forensis/
  evidence_store/
  work/
  logs/
  config/
```

## Source lines 1120–1126 (untyped)

```
evidence_store/
  objects/
  artifacts/
  index/
  quarantine/
```

## Source lines 1132–1137 (untyped)

```
objects/
  blake3/
    ab/
      abcd...1234.json
```

## Source lines 1163–1169 (untyped)

```
artifacts/
  blake3/
    9f/
      9f00...aa.bin
      9f00...aa.meta.json
```

## Source lines 1193–1198 (untyped)

```
index/
  path_observations.sqlite
  stream_fingerprints.sqlite
  build_info.json
```

## Source lines 1216–1221 (untyped)

```
quarantine/
  unreadable/
  corrupted/
  partial/
```

## Source lines 1235–1244 (untyped)

```
work/
  sessions/
    2026-01-24T15-03-22Z_7f3a.../
      inputs.json
      ffprobe.json
      temp_frames/
      temp_audio/
      scratch/
```

## Source lines 1256–1261 (untyped)

```
logs/
  engine.log
  sessions/
    2026-01-24T15-03-22Z_7f3a....log
```

## Source lines 1271–1282 (untyped)

```
config/
  settings.json
  policies/
    evidence_policy_v1.json
    decode_policy_sw_v1.json
    normalization_v1.json
  toolchain/
    ffmpeg/
      windows-x64/
      linux-x64/
```

## Source lines 1357–1363 (untyped)

```
/home/deck/ai-computer-diagnostician/aletheia-forensis/
  config/
  evidence_store/
  logs/
  work/
```

## Source lines 1369–1371 (bash)

```bash
tree -a -L 5 /home/deck/ai-computer-diagnostician/aletheia-forensis
```

## Source lines 1375–1377 (bash)

```bash
sudo pacman -S tree        # SteamOS / Arch-based
```

## Source lines 1381–1383 (bash)

```bash
find /home/deck/ai-computer-diagnostician/aletheia-forensis -maxdepth 5 -print
```

## Source lines 1389–1391 (bash)

```bash
tree -d -L 5 /home/deck/ai-computer-diagnostician/aletheia-forensis
```

## Source lines 1432–1447 (untyped)

```
aletheia-forensis/
├── config
├── evidence_store
│   ├── artifacts
│   ├── index
│   ├── objects
│   └── quarantine
│       ├── corrupted
│       ├── partial
│       └── unreadable
├── logs
│   └── logs
└── work
    └── sessions
```

## Source lines 1469–1472 (untyped)

```
logs/
└── logs/
```

## Source lines 1478–1482 (untyped)

```
logs/
  engine.log        (later)
  sessions/         (later)
```

## Source lines 1486–1488 (bash)

```bash
rmdir /home/deck/ai-computer-diagnostician/aletheia-forensis/logs/logs
```

## Source lines 1504–1509 (untyped)

```
objects/
  blake3/
artifacts/
  blake3/
```

## Source lines 1516–1519 (bash)

```bash
mkdir -p evidence_store/objects/blake3
mkdir -p evidence_store/artifacts/blake3
```

## Source lines 1529–1531 (bash)

```bash
mkdir -p config/policies
```

## Source lines 1628–1646 (untyped)

```
aletheia-forensis/
├── config/
│   └── policies/
├── evidence_store/
│   ├── artifacts/
│   │   └── blake3/
│   ├── index/
│   ├── objects/
│   │   └── blake3/
│   └── quarantine/
│       ├── corrupted/
│       ├── partial/
│       └── unreadable/
├── logs/
│   └── sessions/
└── work/
    └── sessions/
```

## Source lines 1654–1671 (bash)

```bash
# 1) Remove the mistakenly nested config
rmdir /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/config/policies
rmdir /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/config

# 2) Move the blake3 shard dirs up to the correct place
mv /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/evidence_store/artifacts/blake3 \
   /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/artifacts/

mv /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/evidence_store/objects/blake3 \
   /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/objects/

# 3) Remove the now-empty mistaken nested evidence_store
rmdir /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/evidence_store/artifacts
rmdir /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/evidence_store/objects
rmdir /home/deck/ai-computer-diagnosticician/aletheia-forensis/evidence_store/evidence_store 2>/dev/null || true
rmdir /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/evidence_store
```

## Source lines 1675–1677 (bash)

```bash
mkdir -p /home/deck/ai-computer-diagnostician/aletheia-forensis/config/policies
```

## Source lines 1681–1683 (bash)

```bash
tree -a -L 4 /home/deck/ai-computer-diagnostician/aletheia-forensis
```

## Source lines 1775–1778 (untyped)

```
work/sessions/<session_id>/
logs/sessions/<session_id>.log
```

## Source lines 1797–1802 (bash)

```bash
ffprobe -version
ffmpeg -version
uname -a              # Linux / SteamOS
cat /etc/os-release   # Linux / SteamOS
```

## Source lines 1843–1845 (bash)

```bash
b3sum "<file>"
```

## Source lines 1848–1850 (bash)

```bash
sha256sum "<file>"
```

## Source lines 1871–1873 (untyped)

```
evidence_store/objects/blake3/<hash>.json
```

## Source lines 1896–1903 (bash)

```bash
ffprobe -v error \
  -print_format json \
  -show_format \
  -show_streams \
  -show_chapters \
  "<file>"
```

## Source lines 1918–1920 (untyped)

```
evidence_store/artifacts/blake3/<ffprobe_raw_hash>.json
```

## Source lines 1982–1984 (untyped)

```
<hash>.json.tmp
```

## Source lines 2007–2012 (untyped)

```
evidence_store/
├── objects/blake3/<file_hash>.json
├── artifacts/blake3/<ffprobe_hash>.json
├── artifacts/blake3/<toolchain_hash>.txt
```

## Source lines 2054–2056 (untyped)

```
evidence_store/objects/blake3/ab/ab3f9c1e7c4e2a9d6f0c8a4d9f2c7e1b0a8d4c6f1e9a2b3c4d5e6f7a8b9.json
```

## Source lines 2062–2179 (json)

```json
{
  "evidence_version": "1.0",
  "policy_version": "1.0",
  "normalization_version": "1.0",

  "content_id": {
    "algo": "blake3",
    "value": "ab3f9c1e7c4e2a9d6f0c8a4d9f2c7e1b0a8d4c6f1e9a2b3c4d5e6f7a8b9",
    "scope": "file_bytes"
  },

  "observations": [
    {
      "observed_at": "2026-01-24T18:42:11Z",
      "scan_mode": "fast",

      "source_path": "/mnt/media/Movies/The.Matrix.1999.mkv",

      "platform": {
        "os": "linux",
        "distro": "SteamOS",
        "kernel": "6.5.0-valve",
        "arch": "x86_64"
      },

      "toolchain": {
        "ffprobe_version": "7.1",
        "ffmpeg_version": "7.1",
        "hashing_tool": "b3sum 1.5.0"
      },

      "file_stat": {
        "size_bytes": 8573412234,
        "mtime_ns": 1706112229123456789,
        "inode": 3819241
      },

      "container": {
        "format": "matroska",
        "duration_us": 8165342000,
        "bitrate_bps": 8412000
      },

      "streams": [
        {
          "index": 0,
          "type": "video",
          "codec": {
            "raw": "H264",
            "normalized": "h264"
          },
          "profile": "High",
          "level": "4.1",
          "width": 1920,
          "height": 1080,
          "pix_fmt": "yuv420p",
          "bit_depth": 8,
          "color": {
            "primaries": "bt709",
            "transfer": "bt709",
            "matrix": "bt709"
          },
          "frame_rate": {
            "num": 24000,
            "den": 1001
          }
        },
        {
          "index": 1,
          "type": "audio",
          "codec": {
            "raw": "DTS",
            "normalized": "dts"
          },
          "channels": 6,
          "channel_layout": "5.1",
          "sample_rate_hz": 48000,
          "language": "eng"
        }
      ],

      "chapters": {
        "count": 16
      },

      "subtitles": {
        "count": 1,
        "languages": ["eng"]
      },

      "artifacts": [
        {
          "type": "ffprobe_raw_json",
          "hash": "blake3:9f00d1c8a7e6b5a4c3d2e1f0a9b8c7d6e5f4a3b2c1d0e9f8a7b6c5d4"
        },
        {
          "type": "toolchain_probe",
          "hash": "blake3:aa1bb2cc3dd4ee5ff60718293a4b5c6d7e8f90123456789abcdef0123456789"
        }
      ],

      "command_signatures": [
        {
          "hash": "blake3:1e9a44d2c0b5a7c9d6f8e3b1a2c4d5e6f708192a3b4c5d6e7f8091a2b3c4"
        }
      ],

      "confidence_flags": [
        "GAP_NO_FRAMECOUNT",
        "GAP_NO_DECODE_VERIFICATION",
        "GAP_NO_STREAM_HASHES",
        "GAP_NO_PERCEPTUAL_FINGERPRINTS"
      ]
    }
  ]
}
```

## Source lines 2266–2269 (untyped)

```
work/sessions/<session_id>/
logs/sessions/<session_id>.log
```

## Source lines 2285–2287 (untyped)

```
evidence_store/objects/blake3/<file_hash>.json
```

## Source lines 2307–2314 (bash)

```bash
ffmpeg -v error \
  -i "<file>" \
  -map 0:v:0 \
  -c copy \
  -f data \
  pipe:1 | b3sum
```

## Source lines 2317–2324 (bash)

```bash
ffmpeg -v error \
  -i "<file>" \
  -map 0:a:0 \
  -c copy \
  -f data \
  pipe:1 | b3sum
```

## Source lines 2371–2378 (bash)

```bash
ffmpeg -v error \
  -ss <t> -t 60 \
  -i "<file>" \
  -map 0:v:0 \
  -an \
  -f null -
```

## Source lines 2388–2390 (untyped)

```
evidence_store/artifacts/blake3/<decode_log_hash>.txt
```

## Source lines 2411–2418 (bash)

```bash
ffmpeg -v error \
  -ss <t> -t 60 \
  -i "<file>" \
  -map 0:v:0 \
  -vf "fps=1,scale=320:180,format=gray" \
  -f rawvideo pipe:1 | b3sum
```

## Source lines 2565–2568 (untyped)

```
work/sessions/<session_id>/
logs/sessions/<session_id>.log
```

## Source lines 2592–2599 (bash)

```bash
ffmpeg -v error \
  -xerror \
  -hwaccel none \
  -i "<file>" \
  -map 0 \
  -f null -
```

## Source lines 2610–2612 (untyped)

```
evidence_store/artifacts/blake3/<full_decode_log_hash>.txt
```

## Source lines 2625–2632 (bash)

```bash
ffprobe -v error \
  -select_streams v:0 \
  -count_frames \
  -show_entries stream=nb_read_frames \
  -of json \
  "<file>"
```

## Source lines 2636–2642 (bash)

```bash
ffmpeg -v error \
  -hwaccel none \
  -i "<file>" \
  -map 0:v:0 \
  -f null -
```

## Source lines 2670–2677 (bash)

```bash
ffmpeg -v error \
  -ss <t> \
  -i "<file>" \
  -frames:v 1 \
  -vf "scale=256:144:flags=lanczos,format=gray" \
  -f rawvideo pipe:1 | b3sum
```

## Source lines 2703–2711 (bash)

```bash
ffmpeg -v error \
  -ss <t> -t 30 \
  -i "<file>" \
  -map 0:a:0 \
  -vn \
  -af "aresample=48000,pan=stereo" \
  -f s16le pipe:1 | b3sum
```

## Source lines 2725–2732 (bash)

```bash
ffprobe -v error \
  -select_streams v:0 \
  -show_frames \
  -show_entries frame=key_frame,pkt_pts_time \
  -of json \
  "<file>"
```

## Source lines 3739–3747 (untyped)

```
Subsystem 1: Evidence & Fingerprinting Engine
        ↓
Subsystem 2: Identity Resolution & Cut Logic   ← YOU ARE HERE
        ↓
Subsystem 3: Duplicate Detection (Identity-level)
        ↓
Subsystem 4: Quality Assessment Engine
```

## Source lines 4223–4225 (json)

```json
"authority_level": "ABSOLUTE | STRONG | CONDITIONAL"
```

## Source lines 4280–4282 (json)

```json
"advisory_only": true
```

## Source lines 4546–4673 (json)

```json
{
  "evidence_version": "1.1",
  "policy_snapshot_id": "policy_v1.0_2026-01-24",
  "normalization_version": "1.0",

  "content_id": {
    "algo": "blake3",
    "value": "9c4e8a1b2d3f7e6c5a0b9d8e7f6a5c4b3a2d1e0f9c8b7a6e5d4c3b2a1f",
    "scope": "file_bytes"
  },

  "observations": [
    {
      "observation_id": "obs_2026-01-24T19:12:44Z_fast",
      "observed_at": "2026-01-24T19:12:44Z",
      "scan_mode": "fast",

      "platform": {
        "os": "linux",
        "distro": "SteamOS",
        "kernel": "6.5.0-valve",
        "arch": "x86_64"
      },

      "claims": [
        {
          "probe_id": "container_duration_probe",
          "claim_type": "DURATION_MS",
          "mutual_exclusion_group": "file:9c4e8a1b:duration",

          "value": {
            "runtime_ms": 8165342
          },

          "authority_level": "CONDITIONAL",

          "extractor": {
            "extractor_id": "ffprobe",
            "version": "7.1",
            "binary_hash": "blake3:aa11bb22cc33dd44ee55ff66778899",
            "config_hash": "blake3:11112222333344445555666677778888",
            "determinism_claim": "deterministic"
          },

          "artifacts": [
            {
              "artifact_type": "ffprobe_raw_json",
              "artifact_hash": "blake3:abcdabcdabcdabcdabcdabcdabcdabcd"
            }
          ]
        },

        {
          "probe_id": "stream_duration_probe",
          "claim_type": "DURATION_MS",
          "mutual_exclusion_group": "file:9c4e8a1b:duration",

          "value": {
            "runtime_ms": 8161120
          },

          "authority_level": "CONDITIONAL",

          "extractor": {
            "extractor_id": "ffmpeg_stream_parse",
            "version": "7.1",
            "binary_hash": "blake3:aa11bb22cc33dd44ee55ff66778899",
            "config_hash": "blake3:99998888777766665555444433332222",
            "determinism_claim": "platform_sensitive"
          },

          "platform_fingerprint": {
            "os": "linux",
            "arch": "x86_64",
            "libc": "glibc-2.39"
          },

          "artifacts": [
            {
              "artifact_type": "ffmpeg_stderr_log",
              "artifact_hash": "blake3:deadbeefdeadbeefdeadbeefdeadbeef"
            }
          ]
        }
      ],

      "conflicts": [
        {
          "conflict_id": "conflict_duration_001",
          "mutual_exclusion_group": "file:9c4e8a1b:duration",
          "conflicting_claims": [
            "container_duration_probe",
            "stream_duration_probe"
          ],
          "conflict_type": "INCOMPATIBLE_VALUES",
          "halt_recommended": true,
          "notes": "Container-reported duration and stream-derived duration differ beyond tolerance under same file_hash."
        }
      ],

      "evidence_expansion_proposals": [
        {
          "proposal_type": "EVIDENCE_EXPANSION",
          "trigger": "CONFLICT_DETECTED",
          "recommended_scan_mode": "deep",

          "target_probe_ids": [
            "full_decode_integrity_probe",
            "exact_frame_count_probe"
          ],

          "rationale": "Conflicting duration claims detected within the same mutual exclusion group. Full decode and exact frame count required to establish authoritative runtime.",

          "estimated_cost_class": "high",
          "requires_human_approval": true
        }
      ],

      "confidence_flags": [
        "CONFLICT_PRESENT",
        "GAP_NO_FULL_DECODE",
        "GAP_NO_FRAMECOUNT"
      ]
    }
  ]
}
```

## Source lines 4850–4858 (untyped)

```
blake3(
  "EvidenceSnapshot:v1" ||
  policy_snapshot_id ||
  join("\n", evidence_ids_sorted) ||
  join("\n", extractor_binary_hashes_sorted) ||
  join("\n", extractor_config_hashes_sorted)
)
```

## Source lines 4898–4900 (untyped)

```
evidence_store/snapshots/blake3/<prefix>/<evidence_snapshot_id>.json
```

## Source lines 4967–4977 (untyped)

```
file_id = blake3(file_bytes)

evidence_id = blake3(
  "EvidenceObject:v1" ||
  file_id ||
  policy_snapshot_id ||
  join("\n", extractor_binary_hashes_sorted) ||
  join("\n", extractor_config_hashes_sorted)
)
```

## Source lines 4999–5002 (untyped)

```
evidence_store/snapshots/
  blake3/
```

## Source lines 5006–5008 (untyped)

```
evidence_store/snapshots/blake3/ab/abcdef...json
```

## Source lines 5059–5066 (json)

```json
"citation": {
  "evidence_id": "...",
  "probe_id": "full_decode_integrity_probe",
  "artifact_hash": "blake3:...",
  "locator": {"type":"text_lines","start":120,"end":140}
}
```

## Source lines 5120–5122 (untyped)

```
config/policies/snapshots/blake3/<id>.json
```

## Source lines 5213–5215 (untyped)

```
file_id = blake3(file_bytes)
```

## Source lines 5226–5234 (untyped)

```
evidence_id = blake3(
  "EvidenceObject:v1\n" ||
  file_id || "\n" ||
  policy_snapshot_id || "\n" ||
  join("\n", extractor_binary_hashes_sorted) || "\n" ||
  join("\n", extractor_config_hashes_sorted) || "\n"
)
```

## Source lines 5249–5251 (untyped)

```
evidence_store/snapshots/blake3/<prefix>/<evidence_snapshot_id>.json
```

## Source lines 5270–5278 (untyped)

```
evidence_snapshot_id = blake3(
  "EvidenceSnapshot:v1\n" ||
  policy_snapshot_id || "\n" ||
  join("\n", evidence_ids_sorted) || "\n" ||
  join("\n", extractor_binary_hashes_sorted) || "\n" ||
  join("\n", extractor_config_hashes_sorted) || "\n"
)
```

## Source lines 5296–5319 (untyped)

```
aletheia-forensis/
├── config/
│   └── policies/
│       └── snapshots/               (recommended; policy immutability)
│           └── blake3/
├── evidence_store/
│   ├── artifacts/
│   │   └── blake3/
│   ├── index/
│   ├── objects/
│   │   └── blake3/
│   ├── snapshots/                   (LOCKED new)
│   │   └── blake3/
│   ├── quarantine/
│   │   ├── corrupted/
│   │   ├── partial/
│   │   └── unreadable/
│   └── locks/                       (recommended; single-writer hardening)
├── logs/
│   └── sessions/
└── work/
    └── sessions/
```

## Source lines 5330–5352 (json)

```json
{
  "evidence_version": "1.2",
  "file_id": "blake3:9c4e8a1b2d3f7e6c5a0b9d8e7f6a5c4b3a2d1e0f9c8b7a6e5d4c3b2a1f",
  "policy_snapshot_id": "blake3:1a2b3c_policy_snapshot_hash",
  "evidence_id": "blake3:7f9a1c_evidence_object_hash",

  "extractor_inventory": {
    "extractor_binary_hashes": [
      "blake3:aa11bb22_ffprobe_bin",
      "blake3:cc33dd44_ffmpeg_bin",
      "blake3:ee55ff66_b3sum_bin"
    ],
    "extractor_config_hashes": [
      "blake3:1111_ffprobe_config",
      "blake3:2222_ffmpeg_config",
      "blake3:3333_b3sum_config"
    ]
  },

  "observations": []
}
```

## Source lines 5356–5387 (json)

```json
{
  "evidence_snapshot_version": "1.0",
  "policy_snapshot_id": "blake3:1a2b3c_policy_snapshot_hash",

  "file_ids": [
    "blake3:0001_file_hash",
    "blake3:0002_file_hash"
  ],

  "evidence_ids": [
    "blake3:1001_evidence_id",
    "blake3:1002_evidence_id"
  ],

  "extractor_binary_hashes": [
    "blake3:aa11bb22_ffprobe_bin",
    "blake3:cc33dd44_ffmpeg_bin",
    "blake3:ee55ff66_b3sum_bin"
  ],

  "extractor_config_hashes": [
    "blake3:1111_ffprobe_config",
    "blake3:2222_ffmpeg_config",
    "blake3:3333_b3sum_config"
  ],

  "created_timestamp_utc": "2026-01-24T20:11:05Z",

  "evidence_snapshot_id": "blake3:abcd1234_snapshot_id_hash"
}
```

## Source lines 5463–5469 (untyped)

```
policy_snapshot_id = blake3(
  "PolicySnapshot:v1\n" ||
  canonical_json(policy_snapshot) ||
  "\n"
)
```

## Source lines 5482–5484 (untyped)

```
config/policies/snapshots/blake3/<prefix>/<policy_snapshot_id>.json
```

## Source lines 5508–5510 (untyped)

```
evidence_store/locks/
```

## Source lines 5570–5580 (json)

```json
{
  "artifact_hash": "blake3:...",
  "artifact_type": "ffmpeg_stderr_log",
  "artifact_locator": {
    "type": "text_lines",
    "start": 120,
    "end": 140
  }
}
```

## Source lines 5598–5602 (bash)

```bash
mkdir -p /home/deck/ai-computer-diagnostician/aletheia-forensis/config/policies/snapshots/blake3
mkdir -p /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/snapshots/blake3
mkdir -p /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/locks
```

## Source lines 5646–5649 (untyped)

```
snapshot_payload = canonical_json(snapshot_without_signature)
snapshot_signature = ed25519_sign(private_key, snapshot_payload)
```

## Source lines 5660–5666 (json)

```json
"signature": {
  "algo": "ed25519",
  "public_key_id": "key_2026Q1_primary",
  "signature_b64": "..."
}
```

## Source lines 5671–5676 (untyped)

```
config/keys/
  snapshot_signing/
    public/
    private/   (permissions locked; never committed to repo)
```

## Source lines 7590–7592 (untyped)

```
PROJECT_ROOT = /home/deck/ai-computer-diagnostician/aletheia-forensis
```

## Source lines 7640–7645 (bash)

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
mkdir -p src/aletheia_forensis
mkdir -p src/aletheia_forensis/{core,storage,schema,utils}
touch src/aletheia_forensis/__init__.py
```

## Source lines 7651–7665 (python)

```python
from pathlib import Path

PROJECT_ROOT = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")

CONFIG_DIR = PROJECT_ROOT / "config"
EVIDENCE_STORE = PROJECT_ROOT / "evidence_store"

OBJECTS_DIR = EVIDENCE_STORE / "objects" / "blake3"
ARTIFACTS_DIR = EVIDENCE_STORE / "artifacts" / "blake3"
SNAPSHOTS_DIR = EVIDENCE_STORE / "snapshots" / "blake3"
LOCKS_DIR = EVIDENCE_STORE / "locks"

POLICY_SNAPSHOTS_DIR = CONFIG_DIR / "policies" / "snapshots" / "blake3"
```

## Source lines 7673–7690 (python)

```python
import json
from typing import Any

def canonical_json(data: Any) -> str:
    """
    Canonical JSON serialization.
    - Sorted keys
    - UTF-8
    - No insignificant whitespace
    """
    return json.dumps(
        data,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
    )
```

## Source lines 7698–7718 (python)

```python
import os
import tempfile
from pathlib import Path

def atomic_write(path: Path, data: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.NamedTemporaryFile(
        mode="w",
        encoding="utf-8",
        dir=str(path.parent),
        delete=False,
    ) as tmp:
        tmp.write(data)
        tmp.flush()
        os.fsync(tmp.fileno())
        tmp_path = Path(tmp.name)

    os.replace(tmp_path, path)
```

## Source lines 7726–7767 (python)

```python
from pathlib import Path
import time
import os

class LockError(RuntimeError):
    pass

class FileLock:
    def __init__(self, lock_path: Path):
        self.lock_path = lock_path
        self.fd = None

    def acquire(self, timeout: float | None = None):
        start = time.time()
        self.lock_path.parent.mkdir(parents=True, exist_ok=True)

        while True:
            try:
                self.fd = os.open(
                    self.lock_path,
                    os.O_CREAT | os.O_EXCL | os.O_RDWR,
                )
                return
            except FileExistsError:
                if timeout is not None and time.time() - start > timeout:
                    raise LockError(f"Could not acquire lock: {self.lock_path}")
                time.sleep(0.05)

    def release(self):
        if self.fd is not None:
            os.close(self.fd)
            os.unlink(self.lock_path)
            self.fd = None

    def __enter__(self):
        self.acquire()
        return self

    def __exit__(self, exc_type, exc, tb):
        self.release()
```

## Source lines 7775–7791 (python)

```python
class SchemaError(ValueError):
    pass

def require_fields(obj: dict, required: set[str], schema_version: str):
    missing = required - obj.keys()
    if missing:
        raise SchemaError(
            f"Schema {schema_version}: missing required fields: {sorted(missing)}"
        )

def reject_unknown_version(version: str, supported: set[str]):
    if version not in supported:
        raise SchemaError(
            f"Unsupported schema_version '{version}', supported={sorted(supported)}"
        )
```

## Source lines 7833–7840 (bash)

```bash
src/aletheia_forensis/
├── __init__.py
├── core/
├── storage/
├── schema/
└── utils/
```

## Source lines 7884–7890 (untyped)

```
aletheia-forensis/
├── evidence_store/
├── config/
├── logs/
└── work/
```

## Source lines 7900–7904 (untyped)

```
aletheia-forensis/
└── src/
    └── aletheia_forensis/
```

## Source lines 8027–8029 (bash)

```bash
python -m pip install --user blake3
```

## Source lines 8039–8074 (python)

```python
from __future__ import annotations

from pathlib import Path
from typing import Iterable, Optional
from blake3 import blake3

CHUNK_SIZE = 1024 * 1024  # 1 MiB


def blake3_hex_bytes(data: bytes) -> str:
    return blake3(data).hexdigest()


def blake3_hex_file(path: Path) -> str:
    """
    Hash file bytes deterministically.
    This is authoritative for file_id and binary_hash derivations.
    """
    h = blake3()
    with path.open("rb") as f:
        while True:
            chunk = f.read(CHUNK_SIZE)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def blake3_hex_lines(lines: Iterable[str]) -> str:
    """
    Hash a canonical newline-joined set of strings.
    """
    joined = "\n".join(lines) + "\n"
    return blake3_hex_bytes(joined.encode("utf-8"))
```

## Source lines 8080–8111 (python)

```python
from __future__ import annotations

from dataclasses import dataclass
from typing import Literal, Optional


DeterminismClaim = Literal["deterministic", "platform_sensitive", "heuristic"]


@dataclass(frozen=True)
class ExtractorProvenance:
    extractor_id: str
    version: str
    binary_hash: str  # "blake3:<hex>"
    config_hash: str  # "blake3:<hex>"
    determinism_claim: DeterminismClaim
    platform_fingerprint: Optional[dict] = None  # required if platform_sensitive


@dataclass(frozen=True)
class DeterminismEnvelope:
    # minimum envelope elements for Subsystem 1 artifacts
    file_id: str                     # "blake3:<hex>"
    policy_snapshot_id: str          # "blake3:<hex>"
    evidence_snapshot_id: Optional[str]  # only known when snapshot exists
    schema_versions: dict            # e.g. {"EvidenceObject":"1.2", "PolicySnapshot":"1.0"}
    extractor_binary_hashes: tuple[str, ...]  # canonical-sorted
    extractor_config_hashes: tuple[str, ...]  # canonical-sorted
    model_hash: Optional[str] = None
    advisory_retrieval_set_id: Optional[str] = None
```

## Source lines 8117–8135 (python)

```python
from __future__ import annotations

import platform
import sys


def platform_fingerprint() -> dict:
    """
    Non-authoritative metadata used ONLY when an extractor is platform_sensitive.
    Must be recorded, never used to decide truth.
    """
    return {
        "os": platform.system().lower(),
        "os_release": platform.release(),
        "machine": platform.machine(),
        "python": sys.version.split()[0],
    }
```

## Source lines 8141–8208 (python)

```python
from __future__ import annotations

from dataclasses import asdict
from pathlib import Path
from typing import Any

from aletheia_forensis.utils.canonical_json import canonical_json
from aletheia_forensis.utils.hash import blake3_hex_bytes, blake3_hex_file, blake3_hex_lines


def make_file_id(file_path: Path) -> str:
    return f"blake3:{blake3_hex_file(file_path)}"


def make_policy_snapshot_id(policy_snapshot: dict[str, Any]) -> str:
    payload = "PolicySnapshot:v1\n" + canonical_json(policy_snapshot) + "\n"
    return f"blake3:{blake3_hex_bytes(payload.encode('utf-8'))}"


def make_config_hash(config_obj: dict[str, Any], *, prefix: str = "ExtractorConfig:v1") -> str:
    payload = f"{prefix}\n" + canonical_json(config_obj) + "\n"
    return f"blake3:{blake3_hex_bytes(payload.encode('utf-8'))}"


def make_extractor_binary_hash(binary_path: Path) -> str:
    # Hash the bytes of the executable/binary itself
    return f"blake3:{blake3_hex_file(binary_path)}"


def make_evidence_id(
    *,
    file_id: str,
    policy_snapshot_id: str,
    extractor_binary_hashes_sorted: list[str],
    extractor_config_hashes_sorted: list[str],
) -> str:
    payload_lines = [
        "EvidenceObject:v1",
        file_id,
        policy_snapshot_id,
        *extractor_binary_hashes_sorted,
        "---",
        *extractor_config_hashes_sorted,
        "",
    ]
    return f"blake3:{blake3_hex_lines(payload_lines)}"


def make_evidence_snapshot_id(
    *,
    policy_snapshot_id: str,
    evidence_ids_sorted: list[str],
    extractor_binary_hashes_sorted: list[str],
    extractor_config_hashes_sorted: list[str],
) -> str:
    payload_lines = [
        "EvidenceSnapshot:v1",
        policy_snapshot_id,
        *evidence_ids_sorted,
        "---",
        *extractor_binary_hashes_sorted,
        "---",
        *extractor_config_hashes_sorted,
        "",
    ]
    return f"blake3:{blake3_hex_lines(payload_lines)}"
```

## Source lines 8216–8264 (python)

```python
from __future__ import annotations

import subprocess
from pathlib import Path
from typing import Any, Optional

from aletheia_forensis.core.models import ExtractorProvenance, DeterminismClaim
from aletheia_forensis.core.platform import platform_fingerprint
from aletheia_forensis.core.ids import make_config_hash, make_extractor_binary_hash


def _run_version(binary: Path, args: list[str]) -> str:
    # best-effort extraction of version string (NOT authoritative; recorded for display/audit)
    try:
        out = subprocess.check_output([str(binary), *args], stderr=subprocess.STDOUT, text=True)
        return out.splitlines()[0].strip()[:200]
    except Exception:
        return "unknown"


def build_extractor_provenance(
    *,
    extractor_id: str,
    binary_path: Path,
    config: dict[str, Any],
    determinism_claim: DeterminismClaim,
    version_args: Optional[list[str]] = None,
) -> ExtractorProvenance:
    binary_hash = make_extractor_binary_hash(binary_path)
    config_hash = make_config_hash(config)

    version = "unknown"
    if version_args:
        version = _run_version(binary_path, version_args)

    pf = None
    if determinism_claim == "platform_sensitive":
        pf = platform_fingerprint()

    return ExtractorProvenance(
        extractor_id=extractor_id,
        version=version,
        binary_hash=binary_hash,
        config_hash=config_hash,
        determinism_claim=determinism_claim,
        platform_fingerprint=pf,
    )
```

## Source lines 8274–8309 (python)

```python
from pathlib import Path
from aletheia_forensis.core.ids import make_file_id, make_policy_snapshot_id
from aletheia_forensis.core.extractors import build_extractor_provenance

def main():
    # pick any small file to test hashing
    test_file = Path(__file__)
    print("file_id:", make_file_id(test_file))

    policy = {
        "policy_snapshot_version": "1.0",
        "expected_probes": [],
        "notes": "smoke test",
    }
    print("policy_snapshot_id:", make_policy_snapshot_id(policy))

    # point to ffprobe if present (adjust path if needed)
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
```

## Source lines 8313–8316 (bash)

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
python -m src.aletheia_forensis.dev_smoke_test
```

## Source lines 8348–8350 (bash)

```bash
python --version
```

## Source lines 8361–8363 (bash)

```bash
python -m ensurepip --user
```

## Source lines 8380–8382 (bash)

```bash
export PATH="$HOME/.local/bin:$PATH"
```

## Source lines 8387–8389 (bash)

```bash
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
```

## Source lines 8395–8397 (bash)

```bash
python -m pip --version
```

## Source lines 8405–8407 (bash)

```bash
python -m pip install --user blake3
```

## Source lines 8410–8412 (untyped)

```
~/.local/lib/pythonX.Y/site-packages
```

## Source lines 8420–8425 (bash)

```bash
python - << 'EOF'
from blake3 import blake3
print("blake3 OK:", blake3(b"test").hexdigest())
EOF
```

## Source lines 8449–8451 (bash)

```bash
python -m src.aletheia_forensis.dev_smoke_test
```

## Source lines 8474–8476 (bash)

```bash
python -m ensurepip --user
```

## Source lines 8480–8482 (bash)

```bash
export PATH="$HOME/.local/bin:$PATH"
```

## Source lines 8485–8487 (bash)

```bash
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
```

## Source lines 8490–8492 (bash)

```bash
python -m pip --version
```

## Source lines 8495–8497 (bash)

```bash
python -m pip install --user blake3
```

## Source lines 8500–8505 (bash)

```bash
python - << 'EOF'
from blake3 import blake3
print("blake3 OK:", blake3(b"test").hexdigest())
EOF
```

## Source lines 8510–8512 (bash)

```bash
python -m pip install --user --only-binary=:all: blake3
```

## Source lines 8519–8521 (bash)

```bash
python -m src.aletheia_forensis.dev_smoke_test
```

## Source lines 8588–8590 (bash)

```bash
python -m venv .venv
```

## Source lines 8594–8596 (bash)

```bash
source .venv/bin/activate
```

## Source lines 8602–8604 (bash)

```bash
python -m pip install --upgrade pip
```

## Source lines 8608–8610 (bash)

```bash
python -m pip install blake3
```

## Source lines 8614–8619 (bash)

```bash
python - << 'EOF'
from blake3 import blake3
print("blake3 OK:", blake3(b"test").hexdigest())
EOF
```

## Source lines 8623–8625 (bash)

```bash
python -m src.aletheia_forensis.dev_smoke_test
```

## Source lines 8638–8640 (bash)

```bash
.venv/bin/python -m src.aletheia_forensis.dev_smoke_test
```

## Source lines 8672–8675 (bash)

```bash
which python
python -c "import sys; print(sys.executable); print(sys.prefix)"
```

## Source lines 8689–8691 (bash)

```bash
python -m pip --version
```

## Source lines 8694–8696 (bash)

```bash
python -m pip install blake3
```

## Source lines 8704–8708 (bash)

```bash
python -m ensurepip
python -m pip install --upgrade pip
python -m pip install blake3
```

## Source lines 8716–8721 (bash)

```bash
.venv/bin/python -m pip --version
.venv/bin/python -m ensurepip
.venv/bin/python -m pip install --upgrade pip
.venv/bin/python -m pip install blake3
```

## Source lines 8725–8730 (bash)

```bash
.venv/bin/python - << 'EOF'
from blake3 import blake3
print("blake3 OK:", blake3(b"test").hexdigest())
EOF
```

## Source lines 8736–8738 (bash)

```bash
.venv/bin/python -m src.aletheia_forensis.dev_smoke_test
```

## Source lines 8761–8763 (bash)

```bash
python -m pip --version
```

## Source lines 8766–8769 (bash)

```bash
python -m pip install --upgrade pip
python -m pip install blake3
```

## Source lines 8775–8779 (bash)

```bash
python -m ensurepip
python -m pip install --upgrade pip
python -m pip install blake3
```

## Source lines 8783–8788 (bash)

```bash
python - << 'EOF'
from blake3 import blake3
print("blake3 OK:", blake3(b"test").hexdigest())
EOF
```

## Source lines 8792–8794 (bash)

```bash
python -m src.aletheia_forensis.dev_smoke_test
```

## Source lines 8812–8814 (bash)

```bash
python -m pip install blake3
```

## Source lines 8820–8825 (bash)

```bash
python - << 'EOF'
from blake3 import blake3
print("blake3 OK:", blake3(b"test").hexdigest())
EOF
```

## Source lines 8829–8831 (bash)

```bash
python -m src.aletheia_forensis.dev_smoke_test
```

## Source lines 8862–8867 (bash)

```bash
python - << 'EOF'
from blake3 import blake3
print("blake3 OK:", blake3(b"test").hexdigest())
EOF
```

## Source lines 8871–8873 (bash)

```bash
python -m src.aletheia_forensis.dev_smoke_test
```

## Source lines 8890–8892 (text)

```text
No module named src.aletheia_forensis.dev_smoke_test
```

## Source lines 8904–8906 (bash)

```bash
PYTHONPATH=src python -m aletheia_forensis.dev_smoke_test
```

## Source lines 8917–8919 (bash)

```bash
python src/aletheia_forensis/dev_smoke_test.py
```

## Source lines 8928–8931 (untyped)

```
src/
└── aletheia_forensis/
```

## Source lines 8950–8956 (text)

```text
file_id: blake3:...
policy_snapshot_id: blake3:...
ffprobe binary_hash: blake3:...
ffprobe config_hash: blake3:...
ffprobe version: ffprobe version ...
```

## Source lines 8984–8986 (bash)

```bash
PYTHONPATH=src python -c "import aletheia_forensis; import sys; print('pkg:', aletheia_forensis.__file__); print('PYTHONPATH ok');"
```

## Source lines 9001–9003 (bash)

```bash
ls -la src/aletheia_forensis
```

## Source lines 9015–9017 (bash)

```bash
touch src/aletheia_forensis/__init__.py
```

## Source lines 9021–9056 (bash)

```bash
cat > src/aletheia_forensis/dev_smoke_test.py << 'EOF'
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
EOF
```

## Source lines 9062–9064 (bash)

```bash
PYTHONPATH=src python -m aletheia_forensis.dev_smoke_test
```

## Source lines 9070–9072 (bash)

```bash
PYTHONPATH=src python src/aletheia_forensis/dev_smoke_test.py
```

## Source lines 9095–9097 (bash)

```bash
ls -la src/aletheia_forensis
```

## Source lines 9101–9136 (bash)

```bash
cat > src/aletheia_forensis/dev_smoke_test.py << 'EOF'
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
EOF
```

## Source lines 9140–9142 (bash)

```bash
PYTHONPATH=src python -m aletheia_forensis.dev_smoke_test
```

## Source lines 9174–9176 (bash)

```bash
find src/aletheia_forensis -maxdepth 3 -type f -print
```

## Source lines 9182–9185 (bash)

```bash
mkdir -p src/aletheia_forensis/core
touch src/aletheia_forensis/core/__init__.py
```

## Source lines 9191–9258 (bash)

```bash
cat > src/aletheia_forensis/core/ids.py << 'EOF'
from __future__ import annotations

from pathlib import Path
from typing import Any

from aletheia_forensis.utils.canonical_json import canonical_json
from aletheia_forensis.utils.hash import blake3_hex_bytes, blake3_hex_file, blake3_hex_lines


def make_file_id(file_path: Path) -> str:
    return f"blake3:{blake3_hex_file(file_path)}"


def make_policy_snapshot_id(policy_snapshot: dict[str, Any]) -> str:
    payload = "PolicySnapshot:v1\n" + canonical_json(policy_snapshot) + "\n"
    return f"blake3:{blake3_hex_bytes(payload.encode('utf-8'))}"


def make_config_hash(config_obj: dict[str, Any], *, prefix: str = "ExtractorConfig:v1") -> str:
    payload = f"{prefix}\n" + canonical_json(config_obj) + "\n"
    return f"blake3:{blake3_hex_bytes(payload.encode('utf-8'))}"


def make_extractor_binary_hash(binary_path: Path) -> str:
    return f"blake3:{blake3_hex_file(binary_path)}"


def make_evidence_id(
    *,
    file_id: str,
    policy_snapshot_id: str,
    extractor_binary_hashes_sorted: list[str],
    extractor_config_hashes_sorted: list[str],
) -> str:
    payload_lines = [
        "EvidenceObject:v1",
        file_id,
        policy_snapshot_id,
        *extractor_binary_hashes_sorted,
        "---",
        *extractor_config_hashes_sorted,
        "",
    ]
    return f"blake3:{blake3_hex_lines(payload_lines)}"


def make_evidence_snapshot_id(
    *,
    policy_snapshot_id: str,
    evidence_ids_sorted: list[str],
    extractor_binary_hashes_sorted: list[str],
    extractor_config_hashes_sorted: list[str],
) -> str:
    payload_lines = [
        "EvidenceSnapshot:v1",
        policy_snapshot_id,
        *evidence_ids_sorted,
        "---",
        *extractor_binary_hashes_sorted,
        "---",
        *extractor_config_hashes_sorted,
        "",
    ]
    return f"blake3:{blake3_hex_lines(payload_lines)}"
EOF
```

## Source lines 9266–9299 (bash)

```bash
mkdir -p src/aletheia_forensis/utils
touch src/aletheia_forensis/utils/__init__.py

cat > src/aletheia_forensis/utils/hash.py << 'EOF'
from __future__ import annotations

from pathlib import Path
from typing import Iterable
from blake3 import blake3

CHUNK_SIZE = 1024 * 1024  # 1 MiB


def blake3_hex_bytes(data: bytes) -> str:
    return blake3(data).hexdigest()


def blake3_hex_file(path: Path) -> str:
    h = blake3()
    with path.open("rb") as f:
        while True:
            chunk = f.read(CHUNK_SIZE)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def blake3_hex_lines(lines: Iterable[str]) -> str:
    joined = "\n".join(lines) + "\n"
    return blake3_hex_bytes(joined.encode("utf-8"))
EOF
```

## Source lines 9303–9316 (bash)

```bash
cat > src/aletheia_forensis/utils/canonical_json.py << 'EOF'
import json
from typing import Any

def canonical_json(data: Any) -> str:
    return json.dumps(
        data,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
    )
EOF
```

## Source lines 9322–9324 (bash)

```bash
PYTHONPATH=src python -m aletheia_forensis.dev_smoke_test
```

## Source lines 9365–9368 (bash)

```bash
mkdir -p src/aletheia_forensis/core
touch src/aletheia_forensis/core/__init__.py
```

## Source lines 9375–9414 (bash)

```bash
mkdir -p src/aletheia_forensis/utils
touch src/aletheia_forensis/utils/__init__.py

cat > src/aletheia_forensis/utils/hash.py << 'EOF'
from __future__ import annotations

from pathlib import Path
from typing import Iterable
from blake3 import blake3

CHUNK_SIZE = 1024 * 1024  # 1 MiB


def blake3_hex_bytes(data: bytes) -> str:
    return blake3(data).hexdigest()


def blake3_hex_file(path: Path) -> str:
    """
    Authoritative file-bytes hash. Used for file_id and binary_hash.
    """
    h = blake3()
    with path.open("rb") as f:
        while True:
            chunk = f.read(CHUNK_SIZE)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def blake3_hex_lines(lines: Iterable[str]) -> str:
    """
    Deterministically hash newline-joined lines (LF, with trailing LF).
    """
    joined = "\n".join(lines) + "\n"
    return blake3_hex_bytes(joined.encode("utf-8"))
EOF
```

## Source lines 9419–9486 (bash)

```bash
cat > src/aletheia_forensis/core/ids.py << 'EOF'
from __future__ import annotations

from pathlib import Path
from typing import Any

from aletheia_forensis.utils.canonical_json import canonical_json
from aletheia_forensis.utils.hash import blake3_hex_bytes, blake3_hex_file, blake3_hex_lines


def make_file_id(file_path: Path) -> str:
    return f"blake3:{blake3_hex_file(file_path)}"


def make_policy_snapshot_id(policy_snapshot: dict[str, Any]) -> str:
    payload = "PolicySnapshot:v1\n" + canonical_json(policy_snapshot) + "\n"
    return f"blake3:{blake3_hex_bytes(payload.encode('utf-8'))}"


def make_config_hash(config_obj: dict[str, Any], *, prefix: str = "ExtractorConfig:v1") -> str:
    payload = f"{prefix}\n" + canonical_json(config_obj) + "\n"
    return f"blake3:{blake3_hex_bytes(payload.encode('utf-8'))}"


def make_extractor_binary_hash(binary_path: Path) -> str:
    return f"blake3:{blake3_hex_file(binary_path)}"


def make_evidence_id(
    *,
    file_id: str,
    policy_snapshot_id: str,
    extractor_binary_hashes_sorted: list[str],
    extractor_config_hashes_sorted: list[str],
) -> str:
    payload_lines = [
        "EvidenceObject:v1",
        file_id,
        policy_snapshot_id,
        *extractor_binary_hashes_sorted,
        "---",
        *extractor_config_hashes_sorted,
        "",
    ]
    return f"blake3:{blake3_hex_lines(payload_lines)}"


def make_evidence_snapshot_id(
    *,
    policy_snapshot_id: str,
    evidence_ids_sorted: list[str],
    extractor_binary_hashes_sorted: list[str],
    extractor_config_hashes_sorted: list[str],
) -> str:
    payload_lines = [
        "EvidenceSnapshot:v1",
        policy_snapshot_id,
        *evidence_ids_sorted,
        "---",
        *extractor_binary_hashes_sorted,
        "---",
        *extractor_config_hashes_sorted,
        "",
    ]
    return f"blake3:{blake3_hex_lines(payload_lines)}"
EOF
```

## Source lines 9491–9493 (bash)

```bash
PYTHONPATH=src python -m aletheia_forensis.dev_smoke_test
```

## Source lines 9534–9638 (bash)

```bash
set -e

cd /home/deck/ai-computer-diagnostician/aletheia-forensis

mkdir -p src/aletheia_forensis/core
mkdir -p src/aletheia_forensis/utils

touch src/aletheia_forensis/core/__init__.py
touch src/aletheia_forensis/utils/__init__.py

cat > src/aletheia_forensis/utils/hash.py << 'EOF'
from __future__ import annotations

from pathlib import Path
from typing import Iterable
from blake3 import blake3

CHUNK_SIZE = 1024 * 1024  # 1 MiB

def blake3_hex_bytes(data: bytes) -> str:
    return blake3(data).hexdigest()

def blake3_hex_file(path: Path) -> str:
    h = blake3()
    with path.open("rb") as f:
        while True:
            chunk = f.read(CHUNK_SIZE)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()

def blake3_hex_lines(lines: Iterable[str]) -> str:
    joined = "\n".join(lines) + "\n"
    return blake3_hex_bytes(joined.encode("utf-8"))
EOF

cat > src/aletheia_forensis/core/ids.py << 'EOF'
from __future__ import annotations

from pathlib import Path
from typing import Any

from aletheia_forensis.utils.canonical_json import canonical_json
from aletheia_forensis.utils.hash import blake3_hex_bytes, blake3_hex_file, blake3_hex_lines

def make_file_id(file_path: Path) -> str:
    return f"blake3:{blake3_hex_file(file_path)}"

def make_policy_snapshot_id(policy_snapshot: dict[str, Any]) -> str:
    payload = "PolicySnapshot:v1\n" + canonical_json(policy_snapshot) + "\n"
    return f"blake3:{blake3_hex_bytes(payload.encode('utf-8'))}"

def make_config_hash(config_obj: dict[str, Any], *, prefix: str = "ExtractorConfig:v1") -> str:
    payload = f"{prefix}\n" + canonical_json(config_obj) + "\n"
    return f"blake3:{blake3_hex_bytes(payload.encode('utf-8'))}"

def make_extractor_binary_hash(binary_path: Path) -> str:
    return f"blake3:{blake3_hex_file(binary_path)}"

def make_evidence_id(
    *,
    file_id: str,
    policy_snapshot_id: str,
    extractor_binary_hashes_sorted: list[str],
    extractor_config_hashes_sorted: list[str],
) -> str:
    payload_lines = [
        "EvidenceObject:v1",
        file_id,
        policy_snapshot_id,
        *extractor_binary_hashes_sorted,
        "---",
        *extractor_config_hashes_sorted,
        "",
    ]
    return f"blake3:{blake3_hex_lines(payload_lines)}"

def make_evidence_snapshot_id(
    *,
    policy_snapshot_id: str,
    evidence_ids_sorted: list[str],
    extractor_binary_hashes_sorted: list[str],
    extractor_config_hashes_sorted: list[str],
) -> str:
    payload_lines = [
        "EvidenceSnapshot:v1",
        policy_snapshot_id,
        *evidence_ids_sorted,
        "---",
        *extractor_binary_hashes_sorted,
        "---",
        *extractor_config_hashes_sorted,
        "",
    ]
    return f"blake3:{blake3_hex_lines(payload_lines)}"
EOF

echo "---- CREATED FILES ----"
ls -la src/aletheia_forensis/core/ids.py src/aletheia_forensis/utils/hash.py

echo "---- FIND (maxdepth 3) ----"
find src/aletheia_forensis -maxdepth 3 -type f -print
```

## Source lines 9642–9644 (bash)

```bash
PYTHONPATH=src python -m aletheia_forensis.dev_smoke_test
```

## Source lines 9670–9849 (untyped)

```
# 1b. Evidence & Fingerprinting Engine

## 🔒 AUTHORITATIVE CONTEXT (CARRY-FORWARD)

This chat is a clean continuation of Subsystem 1: Evidence & Fingerprinting Engine.

All governance addenda below are LOCKED and must be treated as authoritative.
Nothing in this chat may weaken, reinterpret, or bypass them.

---

## 🔒 PROJECT CHARTER (AUTHORITATIVE – DO NOT MODIFY)

Aletheia Forensis defines and enforces truth, quality, and correctness for a
personal movie library.

The system analyzes, explains, and proposes — it never silently acts.

Primary objectives (priority order):
- Establish truth
- Enforce correctness
- Assess quality
- Protect data
- Produce trusted outputs

Core principles:
- Determinism
- Evidence over assumption
- Safety by design
- Human authority
- Silence/refusal is preferable to being wrong

---

## 🔒 LOCKED GOVERNANCE ADDENDA (GLOBAL)

### Evidence Snapshot Binding
Every persisted artifact (IdentityObject, QualityObject, DuplicateObject,
Plans, Approvals, ArchiveEntries, AdvisoryPackets when authoritative)
MUST bind to an immutable `evidence_snapshot_id` and `policy_snapshot_id`.

Artifacts MUST NOT:
- depend on current-state evidence
- reinterpret evidence at read time
- mix evidence from multiple snapshots

Missing or invalid snapshot binding → HARD FAIL.

---

### Schema Compatibility & Version Enforcement
- Required fields are STRICT → missing = hard fail
- Unknown OPTIONAL fields are ignored
- Unsupported schema_version → hard fail
- No best-effort parsing or implicit defaults

---

### Stop-State Algebra
Allowed stop-states (exclusive):
- RESOLVED
- UNKNOWN
- UNKNOWN_PENDING
- BLOCKED_HUMAN
- CONFLICT
- HALT_CONFLICT
- HALT_STRUCTURAL

Every decision/output MUST declare exactly one.
No aliases or informal variants allowed.

---

### Determinism Envelope & Reproducibility
Artifacts are deterministic ONLY if all are identical:
- file bytes / file_hash
- extractor binary_hash + config_hash
- schema versions
- policy_snapshot_id
- evidence_snapshot_id
- model_hash (if used)
- advisory_retrieval_set_id (if used)

Any change → NEW evaluation → NEW artifact IDs.

---

### Advisory Non-Authority
Advisory data (RAG, heuristics, ML, external sources) is ALWAYS non-authoritative.
Removing advisory functionality MUST NOT change system behavior.

---

### Authoritative vs Descriptive Data
Authoritative:
- EvidenceObjects, EvidenceSnapshots
- Derived objects bound to evidence
- PolicySnapshots

Descriptive (non-authoritative):
- Filenames, paths
- Embedded media metadata
- Human-readable labels
- Advisory text

Descriptive data MUST NOT influence decisions or stop-states.

---

### No Raw Logs as Authority
Raw logs, console output, filenames, or transient extractor output
are derivation material ONLY and MUST NOT be cited as authority.

---

## 🔒 SUBSYSTEM 1 SCOPE (RECONFIRMED)

Subsystem 1:
- Extracts local, verifiable evidence
- Produces EvidenceObjects and EvidenceSnapshots
- Records extractor provenance and determinism envelope
- Emits explicit EvidenceGap objects on failure

Subsystem 1 DOES NOT:
- determine identity
- rank quality
- decide duplicates
- propose actions
- use online metadata

---

## IMPLEMENTATION STATUS (TRUTHFUL)

### Completed
- Governance fully locked
- Disk layout finalized
- Python project structure created under:
  `src/aletheia_forensis/`
- Virtual environment (.venv) created and active
- blake3 installed successfully in venv
- Canonical JSON helper implemented
- Atomic write + lock primitives implemented
- Schema hard-fail validation helper implemented

### NOT YET IMPLEMENTED (INTENTIONALLY)
- `file_id` hashing module
- `policy_snapshot_id` persistence to disk
- `ExtractorProvenance` model
- `DeterminismEnvelope` model
- EvidenceObject writer (immutable, locked, atomic)
- EvidenceSnapshot writer
- Smoke test execution (blocked earlier by missing modules)

No EvidenceObjects or EvidenceSnapshots have been written yet.

---

## CURRENT GOAL FOR THIS CHAT

Resume Subsystem 1 implementation cleanly, starting with:

1. Deterministic ID primitives:
   - file_id
   - policy_snapshot_id
   - extractor binary_hash / config_hash

2. EvidenceObject construction (header-only, no probes yet)

3. EvidenceSnapshot construction and persistence

All implementation MUST:
- respect locked governance
- hard-fail on schema or snapshot violations
- use atomic writes + locks
- never rely on descriptive data

No code beyond Subsystem 1 is permitted in this chat.
```

## Source lines 9925–9927 (untyped)

```
policy_snapshot_id = blake3("PolicySnapshot:v1\n" + canonical_json(policy) + "\n")
```

## Source lines 9962–9965 (untyped)

```
manifest = { "files":[{"path": "...", "hash":"blake3:..."}, ...] }
binary_hash = blake3("ExtractorManifest:v1\n" + canonical_json(manifest) + "\n")
```

## Source lines 10011–10013 (untyped)

```
src/aletheia_forensis/
```

## Source lines 10179–10203 (untyped)

```
This chat is a clean continuation of Subsystem 1: Evidence & Fingerprinting Engine.

All governance, definitions, and constraints for Subsystem 1 are already LOCKED.
No authoritative artifacts have been produced yet; all prior work was code
scaffolding only.

Definitions confirmed before coding:
- file_hash = blake3(file_bytes) (authoritative)
- file_id == file_hash (identical string form)
- policy_snapshot_id = blake3("PolicySnapshot:v1\n" + canonical_json(policy) + "\n")
- extractor.binary_hash hashes the actual executable or build artifact bytes
- version strings are descriptive only

Goal of this chat:
Resume Subsystem 1 implementation cleanly, starting with deterministic ID
primitives and then immutable persistence (PolicySnapshots, EvidenceObjects,
EvidenceSnapshots), strictly enforcing:
- schema hard-fail
- atomic writes + locks
- evidence_snapshot binding
- determinism envelope

Proceed with Phase 2 implementation.
```
