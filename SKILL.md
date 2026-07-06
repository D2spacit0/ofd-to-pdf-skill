---
name: ofd-to-pdf
description: Convert OFD (Open Fixed-layout Document, GB/T 33190-2016) files to PDF. Use when the user asks to convert .ofd files, says "ofd to pdf", makes a Chinese-language OFD conversion request, provides an OFD document and wants a PDF, or needs debug XML output for OFD conversion issues. Prefer the high-fidelity Spire.PDF backend inspired by taurusxin/Ofd2Pdf on Windows; use easyofd as a fallback/debug backend.
---

# OFD to PDF

## Overview

Prefer `scripts/ofd2pdf_spire.ps1` on Windows. It follows the practical rendering path from `taurusxin/Ofd2Pdf`: load `Spire.Pdf.Conversion.OfdConverter` and call `ToPdf(output)`. This usually preserves table layout better than redrawing text with `easyofd`.

Keep `scripts/ofd2pdf.py` as the easyofd fallback/debug backend. It follows the pattern from `gqx123/claude-skill-ofd2pdf`: read the OFD bytes, base64-encode them, pass them to `easyofd.OFD.read`, then write `OFD.to_pdf()` bytes to disk.

## Workflow

1. Confirm the input file exists and has an `.ofd` extension.
2. On Windows, convert with the Spire backend:

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "<skill-dir>\scripts\ofd2pdf_spire.ps1" "C:\path\input.ofd" "C:\path\output.pdf" -Overwrite
```

The Spire script downloads the `taurusxin/Ofd2Pdf` 1.2 release into `%LOCALAPPDATA%\CodexOfd2Pdf\Ofd2Pdf_1.2` when its `Spire.Pdf.dll` is not already available.

3. Verify the output PDF opens and has the expected page count. For table-heavy OFD files, inspect at least the first page render.

4. If the Spire backend is unavailable, check whether `easyofd` is installed:

```powershell
python "<skill-dir>\scripts\ofd2pdf.py" --check
```

5. If `easyofd` is missing, install it only when appropriate for the current task/environment:

```powershell
python -m pip install easyofd
```

6. Convert with easyofd:

```powershell
python "<skill-dir>\scripts\ofd2pdf.py" "C:\path\input.ofd"
```

7. Convert with an explicit output path:

```powershell
python "<skill-dir>\scripts\ofd2pdf.py" "C:\path\input.ofd" "C:\path\output.pdf"
```

8. If easyofd layout/content looks wrong, rerun with debug XML output:

```powershell
python "<skill-dir>\scripts\ofd2pdf.py" "C:\path\input.ofd" --debug
```

After conversion, report the PDF path and file size to the user.

## Practical Notes

- Base64 input is important: `easyofd` expects OFD content as a base64 string for this path.
- Spire.PDF often gives better visual fidelity for tables and fixed-layout pages because it renders OFD directly instead of reconstructing layout manually.
- `--debug` maps to `save_xml=True` and writes an XML parse directory named `<ofd-stem>_xml`; use it only when diagnosing conversion problems.
- Font warnings such as `'name' table stringOffset incorrect` can often be ignored if the PDF renders correctly.
- ASN.1/signature warnings may mean seal or stamp images were not extracted, while main document content may still convert.
- Some OFD files with complex layout, custom fonts, or signatures may not match the original perfectly.

## Safety

- Do not claim fidelity is guaranteed; inspect or sample the resulting PDF when the document is important. Prefer Spire first when the user already reported easyofd layout problems.
- Do not overwrite an existing PDF unless the user asked for that output path or accepts replacement.
- Do not install Python packages globally when the user only asked whether conversion is possible. Prefer checking first, then install only as needed for an actual conversion.
- If `easyofd` installation fails on a very new Python version, try another installed Python with stable wheel support.
