# User scope, rename, real-world test evidence

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9d. AI Operator _ Library Doctor_69815a35-efa8-8330-bc74-71c2b9a84017.raw.json` (blob `70ee9da5f6b7ab674fc110a095fbceebe5765494`); Markdown blob `a86c333e204fd67d76b40bb3df3d08757c94229b`. Historical evidence only, not new authorization or runtime certification.

## Source user message `e08cfa57-f60d-4bad-92b0-6891574f48c6`

no, I need this to know that this is a TV show or it can't get it right. it is a tv show mislabeled as the default that the ripping software made it, based off of the dvd. not that that should matter. but I need to know that you are identifying this file as a tv show.

---

## Source user message `306765de-368f-446e-b3d0-9aa2c5e12fbf`

I don't know how difficult it would be at this stage, but maybe we should just rename this file to dev_diagnosis_test.py instead of specifying this for movies. I want this to be able to do both. period. I want it to be able to tell if there are different directories for both and scan and repair accordingly.

---

## Source user message `189ec557-2c07-409a-ba0c-94ba9f414f57`

I want to rename cleanly and I don't think it will be that big of a deal the way we're doing hand-offs now. you get a tree at the beginning and we can just make sure all of this is in the hand-off. lets do a clean break

---

## Source user message `09d8956d-ae72-4530-bf27-e7d9a62cfda5`

I want to rename this file so that the end result is dev_diagnosis_test.py. I don't know if you asked because you needed confirmation, but I don't want to have to confirm each and every step either.

---

## Source user message `61c88d0e-d73a-442c-a840-c40bc3febf0d`

the problem with this way is there are mini-series that have longer episodes...

---

## Source user message `fe56cc82-dc0c-40af-a333-f9eff10f0562`

(deck@steamdeck aletheia-forensis)$ find "/run/media/deck/20 TB/TV Shows/Taken" -type f \
  \( -iname "*.mkv" -o -iname "*.mp4" -o -iname "*.avi" -o -iname "*.mov" -o -iname "*.m4v" \) \
  -print0 | xargs -0 -n 1 ffprobe -v error -show_entries format=duration -of default=nk=1:nw=1 \
  | awk '{print $1}' | sort -nr | head -n 1
[mpeg4 @ 0x55835a2a24c0] header damaged
[mpeg4 @ 0x561aedb574c0] header damaged
[mpeg4 @ 0x55e6e1f314c0] header damaged
[mpeg4 @ 0x55f71df984c0] header damaged
[mpeg4 @ 0x55c7c44704c0] header damaged
[mpeg4 @ 0x55e334ec84c0] header damaged
[mpeg4 @ 0x55977ee3d4c0] header damaged
[mpeg4 @ 0x55b844c474c0] header damaged
[mpeg4 @ 0x55b25b0cf4c0] header damaged
[mpeg4 @ 0x556fcd7014c0] header damaged
5449.335622
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `213c922a-faf1-4b36-bf79-5c4b418b675d`

(deck@steamdeck aletheia-forensis)$ find "/run/media/deck/20 TB/TV Shows/V" -type f \
  \( -iname "*.mkv" -o -iname "*.mp4" -o -iname "*.avi" -o -iname "*.mov" -o -iname "*.m4v" \) \
  -print0 | xargs -0 -n 1 ffprobe -v error -show_entries format=duration -of default=nk=1:nw=1 \
  | awk '{print $1}' | sort -nr | head -n 1
39096.252000
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `c6cc3a29-c086-4d07-a2a2-691a582dec38`

there is NO way this is acurate... there are 3 videos in that V tv mini-series... you're adding them all together.

---

## Source user message `dc983f4c-c512-43bd-a389-bb10679d411a`

(deck@steamdeck aletheia-forensis)$ find "/run/media/deck/20 TB/TV Shows/V" -type f \
  \( -iname "*.mkv" -o -iname "*.mp4" -o -iname "*.avi" -o -iname "*.mov" -o -iname "*.m4v" \) \
  -print0 | xargs -0 -n 1 -I{} sh -c 'd=$(ffprobe -v error -show_entries format=duration -of default=nk=1:nw=1 "{}" 2>/dev/null | head -n 1); if [ -n "$d" ]; then printf "%012.3f %s\n" "$d" "{}"; fi' \
  | sort -nr | head -n 10
xargs: warning: options --max-args and --replace/-I/-i are mutually exclusive, ignoring previous --max-args value
00039096.252 /run/media/deck/20 TB/TV Shows/V/Season_1/V-Season_1-Disk_2.mkv
00022521.082 /run/media/deck/20 TB/TV Shows/V/Season_1/V-Season_1-Disk_1.mkv
00021107.336 /run/media/deck/20 TB/TV Shows/V/Season_1/V-Season_1-Disk_3.mkv
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `6342592d-d5e9-461e-89fe-a36939c7b70f`

I tried to push back on this idea anyway because I didn't like it

---

## Source user message `c9f29052-3a84-431f-850e-cdf8a027c5fe`

how about both

---

## Source user message `1531fee7-b99e-4c2c-be98-8501852c90ea`

(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/pytest -q
..................................................................................................................              [100%]
(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/python -m aletheia_forensis.dev_diagnosis_test "/path/to/your/test/folder" 
media_root must be an existing directory: /path/to/your/test/folder
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `5cbe39e6-8361-493f-b732-29ba8a9b5d85`

(130)(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/python -m aletheia_forensis.dev_diagnosis_test "/run/media/deck/20 TB/TV Shows/V"
DEV_DIAGNOSIS_TEST_OK
media_root: /run/media/deck/20 TB/TV Shows/V
policy_snapshot_id: blake3:338de18b317082d537a6165697cba64fc2d7725eda9cf6cd742daef20157fab1
evidence_snapshot_id: blake3:919f58f8949963193dc0f1936171dbfefea2cf28b7db3205096e959193ef9436
toolchain_manifest_id: toolchain_dev_diagnosis_test_v1
num_files: 3
ffprobe_available: True
ffprobe_durations (path | raw_seconds | rounded_seconds):
 - /run/media/deck/20 TB/TV Shows/V/Season_1/V-Season_1-Disk_1.mkv | 22521.082 | 22521
 - /run/media/deck/20 TB/TV Shows/V/Season_1/V-Season_1-Disk_2.mkv | 39096.252 | 39096
 - /run/media/deck/20 TB/TV Shows/V/Season_1/V-Season_1-Disk_3.mkv | 21107.336 | 21107
episodic_candidates (evidence_object_id | reason | path):
Traceback (most recent call last):
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/schema/validate.py", line 80, in validate_schema_strict
    jsonschema.validate(instance=obj, schema=schema)
    ~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/.venv/lib/python3.13/site-packages/jsonschema/validators.py", line 1332, in validate
    raise error
jsonschema.exceptions.ValidationError: [] should be non-empty

Failed validating 'minItems' in schema['properties']['findings']:
    {'type': 'array',
     'minItems': 1,
     'items': {'type': 'object',
               'additionalProperties': False,
               'required': ['finding_code',
                            'severity',
                            'stop_state',
                            'authoritative_refs'],
               'properties': {'finding_code': {'type': 'string',
                                               'minLength': 1},
                              'severity': {'type': 'string',
                                           'enum': ['INFO',
                                                    'WARNING',
                                                    'ACTIONABLE']},
                              'stop_state': {'type': 'string',
                                             'enum': ['RESOLVED',
                                                      'UNKNOWN',
                                                      'UNKNOWN_PENDING',
                                                      'BLOCKED_HUMAN',
                                                      'CONFLICT',
                                                      'HALT_CONFLICT',
                                                      'HALT_STRUCTURAL']},
                              'authoritative_refs': {'type': 'array',
                                                     'minItems': 1,
                                                     'items': {'type': 'string',
                                                               'minLength': 1}},
                              'recommended_action': {'type': 'string'},
                              'explanation': {'type': 'string'}}}}

On instance['findings']:
    []

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "<frozen runpy>", line 198, in _run_module_as_main
  File "<frozen runpy>", line 88, in _run_code
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dev_diagnosis_test.py", line 639, in <module>
    main()
    ~~~~^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dev_diagnosis_test.py", line 593, in main
    report = run_operator(operator_scope=operator_scope, doctor=doctor)
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/operator/runner.py", line 59, in run_operator
    out = doctor(operator_scope)
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dev_diagnosis_test.py", line 409, in doctor
    built = build_doctor_report(report)
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/operator/build.py", line 77, in build_doctor_report
    canonical_for_id = canonicalize_doctor_report_for_id(report)
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/operator/build.py", line 25, in canonicalize_doctor_report_for_id
    validate_doctor_report_dict(report)
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/operator/validate.py", line 44, in validate_doctor_report_dict
    validate_schema_strict("doctor_report", report)
    ~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/schema/validate.py", line 82, in validate_schema_strict
    raise SchemaError(str(e)) from e
aletheia_forensis.schema.validate.SchemaError: [] should be non-empty

Failed validating 'minItems' in schema['properties']['findings']:
    {'type': 'array',
     'minItems': 1,
     'items': {'type': 'object',
               'additionalProperties': False,
               'required': ['finding_code',
                            'severity',
                            'stop_state',
                            'authoritative_refs'],
               'properties': {'finding_code': {'type': 'string',
                                               'minLength': 1},
                              'severity': {'type': 'string',
                                           'enum': ['INFO',
                                                    'WARNING',
                                                    'ACTIONABLE']},
                              'stop_state': {'type': 'string',
                                             'enum': ['RESOLVED',
                                                      'UNKNOWN',
                                                      'UNKNOWN_PENDING',
                                                      'BLOCKED_HUMAN',
                                                      'CONFLICT',
                                                      'HALT_CONFLICT',
                                                      'HALT_STRUCTURAL']},
                              'authoritative_refs': {'type': 'array',
                                                     'minItems': 1,
                                                     'items': {'type': 'string',
                                                               'minLength': 1}},
                              'recommended_action': {'type': 'string'},
                              'explanation': {'type': 'string'}}}}

On instance['findings']:
    []
(1)(deck@steamdeck aletheia-forensis)$ 

after this test, I want to start using my new test location.

/run/media/deck/20 TB/diagnosis_test/

---

## Source user message `2453e4b8-caa0-496f-ac05-f0fcf8cfe63d`

(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/python -m aletheia_forensis.dev_diagnosis_test "/run/media/deck/20 TB/diagnosis_test"
DEV_DIAGNOSIS_TEST_OK
media_root: /run/media/deck/20 TB/diagnosis_test
policy_snapshot_id: blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1
evidence_snapshot_id: blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954
toolchain_manifest_id: toolchain_dev_diagnosis_test_v1
num_files: 3
ffprobe_available: True
ffprobe_durations (path | raw_seconds | rounded_seconds):
 - /run/media/deck/20 TB/diagnosis_test/Adjustment Bureau, The (2011)/Adjustment Bureau, The (2011).mkv | 6345.014 | 6345
 - /run/media/deck/20 TB/diagnosis_test/Adjustment_Bureau_The_2011_PG-13/Adjustment_Bureau_The_2011_PG-13.mkv | 6352.006 | 6352
 - /run/media/deck/20 TB/diagnosis_test/BONES_S1_D1_B_Title1(main).mkv | 2656.318 | 2656
episodic_candidates (evidence_object_id | reason | path):
doctor_report_id: dr_9a2f3cf3aea0c8bbc7fc6ced71456c004a1ed780ee0356bac3202f2e339f2f02
doctor_report_path: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/operator_reports/dr_9a2f3cf3aea0c8bbc7fc6ced71456c004a1ed780ee0356bac3202f2e339f2f02.json
doctor_findings: 1
doctor_findings_verified: POSSIBLE_SAME_RUNTIME
(deck@steamdeck aletheia-forensis)$ 

ok, you asked me to give you a file that YOU gave me last. this is unacceptable. why are you acting stupid?

---

## Source user message `86e95ce8-292f-422f-8db5-77d6abac8618`

(deck@steamdeck aletheia-forensis)$ ffprobe -v error -print_format json -show_format -show_streams -show_chapters "/run/media/deck/20 TB/diagnosis_test/BONES_S1_D1_B_Title1(main).mkv" > /tmp/bones_ffprobe.json
wc -c /tmp/bones_ffprobe.json
head -n 40 /tmp/bones_ffprobe.json
6838 /tmp/bones_ffprobe.json
{
    "streams": [
        {
            "index": 0,
            "codec_name": "h264",
            "codec_long_name": "H.264 / AVC / MPEG-4 AVC / MPEG-4 part 10",
            "profile": "Main",
            "codec_type": "video",
            "codec_tag_string": "[0][0][0][0]",
            "codec_tag": "0x0000",
            "width": 720,
            "height": 480,
            "coded_width": 720,
            "coded_height": 480,
            "closed_captions": 0,
            "film_grain": 0,
            "has_b_frames": 1,
            "sample_aspect_ratio": "32:27",
            "display_aspect_ratio": "16:9",
            "pix_fmt": "yuv420p",
            "level": 41,
            "chroma_location": "left",
            "field_order": "progressive",
            "refs": 1,
            "is_avc": "true",
            "nal_length_size": "4",
            "r_frame_rate": "30/1",
            "avg_frame_rate": "1000/33",
            "time_base": "1/1000",
            "start_pts": 0,
            "start_time": "0.000000",
            "bits_per_raw_sample": "8",
            "extradata_size": 50,
            "disposition": {
                "default": 1,
                "dub": 0,
                "original": 0,
                "comment": 0,
                "lyrics": 0,
                "karaoke": 0,
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `8bb9581c-0b1d-46d5-bc0e-96b698458e0a`

Next step (one step): make episodic detection also fire on a pure ffprobe-derived duration heuristic (diagnostic-only). This will correctly flag your ~2656s (~44 min) BONES file as episodic-likely without using names/paths.

this is great for testing. but how do we address this in the future when someone has a longer mini-series that has no meta-data, then it will get flagged as a movie.

---

## Source user message `1ed15b40-36e5-40dc-aecb-6ed0e49b378a`

(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/python -m aletheia_forensis.dev_diagnosis_test "/run/media/deck/20 TB/diagnosis_test"
DEV_DIAGNOSIS_TEST_OK
media_root: /run/media/deck/20 TB/diagnosis_test
policy_snapshot_id: blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1
evidence_snapshot_id: blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954
toolchain_manifest_id: toolchain_dev_diagnosis_test_v1
num_files: 3
ffprobe_available: True
ffprobe_durations (path | raw_seconds | rounded_seconds):
 - /run/media/deck/20 TB/diagnosis_test/Adjustment Bureau, The (2011)/Adjustment Bureau, The (2011).mkv | 6345.014 | 6345
 - /run/media/deck/20 TB/diagnosis_test/Adjustment_Bureau_The_2011_PG-13/Adjustment_Bureau_The_2011_PG-13.mkv | 6352.006 | 6352
 - /run/media/deck/20 TB/diagnosis_test/BONES_S1_D1_B_Title1(main).mkv | 2656.318 | 2656
episodic_candidates (evidence_object_id | reason | path):
 - blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811 | duration_cluster:n=2,rel_tol=0.050,min=6345.014,max=6352.006 | /run/media/deck/20 TB/diagnosis_test/Adjustment Bureau, The (2011)/Adjustment Bureau, The (2011).mkv
 - blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a | duration_weak_window:2656.318s | /run/media/deck/20 TB/diagnosis_test/BONES_S1_D1_B_Title1(main).mkv
 - blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9 | duration_cluster:n=2,rel_tol=0.050,min=6345.014,max=6352.006 | /run/media/deck/20 TB/diagnosis_test/Adjustment_Bureau_The_2011_PG-13/Adjustment_Bureau_The_2011_PG-13.mkv
doctor_report_id: dr_a31c3d8fcbcf42393761ab01cae28066464dc987f706c6314e3401d9f493ef1f
doctor_report_path: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/operator_reports/dr_a31c3d8fcbcf42393761ab01cae28066464dc987f706c6314e3401d9f493ef1f.json
doctor_findings: 2
doctor_findings_verified: POSSIBLE_EPISODIC_CONTENT,POSSIBLE_SAME_RUNTIME
(deck@steamdeck aletheia-forensis)$ 
