#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Convert OFD files to PDF with easyofd.

Core conversion pattern is based on:
https://github.com/gqx123/claude-skill-ofd2pdf
"""

from __future__ import annotations

import argparse
import base64
import json
import os
import sys
from pathlib import Path
from typing import Any


def import_easyofd() -> Any:
    try:
        from easyofd import OFD  # type: ignore
    except ImportError as exc:
        raise RuntimeError(
            "Missing dependency: easyofd. Install it with: python -m pip install easyofd"
        ) from exc
    return OFD


def resolve_output_path(input_path: Path, output_arg: str | None) -> Path:
    if output_arg is None:
        return input_path.with_suffix(".pdf")

    output_path = Path(output_arg).expanduser()
    if output_path.exists() and output_path.is_dir():
        return output_path / input_path.with_suffix(".pdf").name

    if output_path.suffix.lower() != ".pdf":
        return output_path.with_suffix(".pdf")

    return output_path


def convert_ofd_to_pdf(
    input_file: str,
    output_file: str | None = None,
    *,
    save_xml: bool = False,
    overwrite: bool = False,
) -> dict[str, Any]:
    input_path = Path(input_file).expanduser().resolve()
    if not input_path.exists():
        raise FileNotFoundError(f"OFD file does not exist: {input_path}")
    if not input_path.is_file():
        raise ValueError(f"Input path is not a file: {input_path}")
    if input_path.suffix.lower() != ".ofd":
        raise ValueError(f"Input file must have .ofd extension: {input_path}")

    output_path = resolve_output_path(input_path, output_file).resolve()
    if output_path.exists() and not overwrite:
        raise FileExistsError(
            f"Output PDF already exists: {output_path}. Use --overwrite to replace it."
        )

    output_path.parent.mkdir(parents=True, exist_ok=True)

    OFD = import_easyofd()
    with input_path.open("rb") as file:
        ofd_b64 = base64.b64encode(file.read()).decode("utf-8")

    ofd = OFD()
    xml_name = f"{input_path.stem}_xml" if save_xml else None
    try:
        ofd.read(ofd_b64, save_xml=save_xml, xml_name=xml_name)
        pdf_bytes = ofd.to_pdf()
    finally:
        if hasattr(ofd, "del_data"):
            ofd.del_data()

    if not pdf_bytes:
        raise RuntimeError("easyofd returned empty PDF bytes")

    with output_path.open("wb") as file:
        file.write(pdf_bytes)

    pdf_header_ok = bytes(pdf_bytes[:4]) == b"%PDF"
    return {
        "input": str(input_path),
        "output": str(output_path),
        "bytes": output_path.stat().st_size,
        "pdf_header_ok": pdf_header_ok,
        "debug_xml": str((Path.cwd() / xml_name).resolve()) if save_xml and xml_name else None,
    }


def check_environment() -> int:
    try:
        import_easyofd()
    except RuntimeError as exc:
        print(str(exc), file=sys.stderr)
        return 1

    print("easyofd is available.")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Convert an OFD file to PDF.")
    parser.add_argument("input", nargs="?", help="Path to the .ofd file.")
    parser.add_argument("output", nargs="?", help="Optional output .pdf path or directory.")
    parser.add_argument("--debug", action="store_true", help="Save parsed XML for debugging.")
    parser.add_argument("--overwrite", action="store_true", help="Overwrite an existing PDF.")
    parser.add_argument("--check", action="store_true", help="Check whether easyofd is installed.")
    parser.add_argument("--json", action="store_true", help="Print conversion result as JSON.")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.check:
        return check_environment()

    if not args.input:
        parser.error("input .ofd file is required unless --check is used")

    try:
        result = convert_ofd_to_pdf(
            args.input,
            args.output,
            save_xml=args.debug,
            overwrite=args.overwrite,
        )
    except Exception as exc:  # noqa: BLE001 - CLI should print any conversion failure.
        print(f"Conversion failed: {exc}", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"Conversion complete: {result['output']}")
        print(f"File size: {result['bytes'] / 1024:.2f} KB")
        if not result["pdf_header_ok"]:
            print("Warning: output does not start with a standard %PDF header.")
        if result["debug_xml"]:
            print(f"Debug XML: {result['debug_xml']}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
