from pathlib import Path
p = Path("src/aletheia_forensis/toolchain/manifest.py")
print("exists:", p.exists())
print("size:", p.stat().st_size if p.exists() else None)
print("----head----")
print(p.read_text("utf-8")[:400] if p.exists() else "")
