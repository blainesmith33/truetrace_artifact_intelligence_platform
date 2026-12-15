# User-provided live movies_test corpus and demonstrated byte identity

Recovery date 2026-12-15. Conversation 697fec86-4854-8327-a849-cd8f77356e01. Markdown blob `e855c52a4e9edeebd7b69df18157fa7699333962`, raw JSON blob `905c7c4f6c18999e7d55ab929b40a1ebfaaaab78`. Source messages preserved as historical evidence; no new authorization or execution.

## Source user message `cd7fd66f-5e60-4778-bed8-e143ade3c364`

ok, I just thought of something. I have made a movies_test/ on my hard drive that only contains 2 movies from different sources with different naming conventions. I want to test it on this folder whenever possible so we can test it on in a live environment/

---

## Source user message `6fecc267-5e62-43b6-a8e3-a84ed82cca26`

(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src python -m aletheia_forensis.dev_movies_test /path/to/movies_test
movies_root must be an existing directory: /path/to/movies_test
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `05458d04-7d65-46bc-ab2d-a19bf05061f9`

(2)(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src python -m aletheia_forensis.dev_movies_test "/home/deck/WHATEVER/movies_test"
movies_root must be an existing directory: /home/deck/WHATEVER/movies_test
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `f5b0feef-3ac0-4550-9908-0ce419cef38e`

(1)(deck@steamdeck aletheia-forensis)$ find /home/deck -type d -name "movies_test" 2>/dev/null
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `d57a105e-fbb8-4e83-9847-71f042247e6b`

/run/media/deck/20 TB/movies_test/

this is where it lives in my steam deck tree.

---

## Source user message `0b397f25-9b63-487f-bcaa-30e7155e0d94`

(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src python -m aletheia_forensis.dev_movies_test "/run/media/deck/20 TB/movies_test"
DEV_MOVIES_TEST_OK
movies_root: /run/media/deck/20 TB/movies_test
policy_snapshot_id: blake3:fc9f1301c02960bbe06ddbcc980c065ce616af41d7b07a158d9b9e51eb7d342d
evidence_snapshot_id: blake3:61132980b808f3dd1fed305bb4c3d598997f5537d62adcecc74ef9fbd50a3589
num_files: 2
evidence_object_ids:
 - blake3:3a7681dac5b023ab9e293ec8fa77489bfcdc3731de71ec23353a141b65ea49a8
 - blake3:3a7681dac5b023ab9e293ec8fa77489bfcdc3731de71ec23353a141b65ea49a8
evidence_object_paths:
 - /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/objects/blake3/bl/blake3:3a7681dac5b023ab9e293ec8fa77489bfcdc3731de71ec23353a141b65ea49a8.json
 - /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/objects/blake3/bl/blake3:3a7681dac5b023ab9e293ec8fa77489bfcdc3731de71ec23353a141b65ea49a8.json
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `3d15d67f-5df1-4317-8ae1-58d605fe0266`

I"m so glad I thought of the test folder for movies_test. this CHANGES EVERYTHING from here on out

---

## Source user message `04a0a23b-90d7-4358-8cf0-02fa570da7ee`

(deck@steamdeck aletheia-forensis)$ source .venv/bin/activate
python - <<'PY'
from pathlib import Path
from blake3 import blake3

root = Path("/run/media/deck/20 TB/movies_test")
files = sorted([p for p in root.rglob("*") if p.is_file()])

print("FILES:", len(files))
for p in files:
    h = blake3()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    print(f"{p} | {p.stat().st_size} | {h.hexdigest()}")
PY
FILES: 2
/run/media/deck/20 TB/movies_test/10,000 BC (2008)/10,000 BC (2008).mp4 | 1359887223 | 66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619
/run/media/deck/20 TB/movies_test/10,000 BC_2008_PG-13/10,000 BC_2008_PG-13.mp4 | 1359887223 | 66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `07a476de-dcc2-4763-872b-36cb87146429`

what I will do is drop "other duplicates" into the folder so that there are more... I had a library, my mom "ripped" hers from the dvds she owned, I got all hers. some WILL be the same, maybe all. but I'll at least try to get a couple different ones.
