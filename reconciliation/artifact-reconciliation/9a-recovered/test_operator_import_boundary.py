import ast
import pathlib


_FORBIDDEN_IMPORT_TOPLEVEL = {
    "os",
    "pathlib",
    "shutil",
    "subprocess",
}


def _walk_py_files():
    base = pathlib.Path(__file__).resolve().parents[1]  # operator/
    for p in base.rglob("*.py"):
        # allow tests to use pathlib for scanning themselves
        if "tests" in p.parts:
            continue
        yield p


def test_operator_import_boundary():
    for path in _walk_py_files():
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    top = alias.name.split(".")[0]
                    assert top not in _FORBIDDEN_IMPORT_TOPLEVEL, (
                        f"Forbidden import '{top}' in {path}"
                    )
            elif isinstance(node, ast.ImportFrom):
                if node.module is None:
                    continue
                top = node.module.split(".")[0]
                assert top not in _FORBIDDEN_IMPORT_TOPLEVEL, (
                    f"Forbidden import '{top}' in {path}"
                )
