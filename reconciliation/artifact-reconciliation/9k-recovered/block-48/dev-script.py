from pathlib import Path
import aletheia_forensis

pkg_dir = Path(aletheia_forensis.__file__).resolve().parent
main_py = pkg_dir / "__main__.py"
print("PACKAGE_DIR:", pkg_dir)
print("__main__.py exists:", main_py.exists())
if main_py.exists():
    txt = main_py.read_text(encoding="utf-8")
    print("__main__.py first 40 lines:")
    print("\n".join(txt.splitlines()[:40]))
