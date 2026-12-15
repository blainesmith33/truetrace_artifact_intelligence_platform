from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict

from aletheia_forensis.operator.build import build_doctor_report


def _build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="python -m aletheia_forensis.runners.doctor_report_cli",
        description="Build (ID-bind) a DoctorReport artifact deterministically.",
    )
    sub = p.add_subparsers(dest="cmd")

    p_build = sub.add_parser("build", help="Compute doctor_report_id and validate the DoctorReport JSON")
    p_build.add_argument(
        "--in",
        dest="in_path",
        required=True,
        help="Input DoctorReport JSON path, or '-' for stdin",
    )
    p_build.add_argument(
        "--out",
        dest="out_path",
        default="-",
        help="Output JSON path, or '-' for stdout (default: '-')",
    )

    return p


def _read_json(path: str) -> Dict[str, Any]:
    if path == "-":
        return json.loads(sys.stdin.read())
    return json.loads(Path(path).read_text(encoding="utf-8"))


def _write_json(path: str, obj: Dict[str, Any]) -> None:
    payload = json.dumps(obj, indent=2, sort_keys=True) + "\n"
    if path == "-":
        sys.stdout.write(payload)
    else:
        Path(path).write_text(payload, encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    parser = _build_parser()
    ns = parser.parse_args(argv)

    if not ns.cmd:
        parser.print_help(sys.stderr)
        return 2

    try:
        if ns.cmd == "build":
            inp = _read_json(ns.in_path)
            out = build_doctor_report(inp)
            _write_json(ns.out_path, out)
            return 0

        parser.print_help(sys.stderr)
        return 2
    except FileNotFoundError as e:
        sys.stderr.write(f"{e}\n")
        return 2
    except json.JSONDecodeError as e:
        sys.stderr.write(f"Invalid JSON: {e}\n")
        return 2
    except Exception as e:
        sys.stderr.write(f"ERROR: {e}\n")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
