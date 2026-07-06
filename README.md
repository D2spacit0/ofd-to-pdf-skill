# OFD to PDF Codex Skill

Language: English | [简体中文](README.zh-CN.md)

Convert OFD (Open Fixed-layout Document, GB/T 33190-2016) files to PDF from Codex or directly from the command line.

The skill prefers a Windows PowerShell backend that uses `Spire.Pdf.Conversion.OfdConverter` from [taurusxin/Ofd2Pdf](https://github.com/taurusxin/Ofd2Pdf), which usually preserves fixed-layout tables better than rebuilding the page manually. It also includes an `easyofd` Python fallback for portability and debugging.

This repository does not vendor Spire.PDF, easyofd, or the upstream Ofd2Pdf release asset. Those dependencies remain under their own licenses and terms.

## Install

Clone this repository into your Codex skills directory:

```powershell
git clone https://github.com/D2spacit0/ofd-to-pdf-skill.git "$env:USERPROFILE\.codex\skills\ofd-to-pdf"
```

Then ask Codex to use the skill:

```text
Use $ofd-to-pdf to convert C:\path\document.ofd to PDF.
```

## Direct Usage

### Windows Spire backend

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File ".\scripts\ofd2pdf_spire.ps1" "C:\path\input.ofd" "C:\path\output.pdf" -Overwrite
```

On first use, the script downloads the `taurusxin/Ofd2Pdf` 1.2 release into `%LOCALAPPDATA%\CodexOfd2Pdf\Ofd2Pdf_1.2` when `Spire.Pdf.dll` is not already present. The downloaded release asset includes third-party binaries; confirm that your usage complies with their licenses before relying on this backend.

### Python easyofd fallback

Requires Python 3.8 or newer and `easyofd`.

Check the dependency:

```powershell
python .\scripts\ofd2pdf.py --check
```

Install the fallback dependency when needed:

```powershell
python -m pip install easyofd
```

Convert an OFD file:

```powershell
python .\scripts\ofd2pdf.py "C:\path\input.ofd" "C:\path\output.pdf" --overwrite
```

Write parser debug XML for troubleshooting:

```powershell
python .\scripts\ofd2pdf.py "C:\path\input.ofd" --debug
```

## Repository Layout

```text
.
|-- SKILL.md
|-- agents/
|   `-- openai.yaml
`-- scripts/
    |-- ofd2pdf.py
    `-- ofd2pdf_spire.ps1
```

## Notes

- PDF fidelity is not guaranteed for every OFD file. Complex layouts, custom fonts, and signatures may need visual inspection.
- The Spire backend is recommended on Windows for table-heavy documents.
- The `easyofd` backend is useful as a fallback and for debug XML output.
- Existing PDF outputs are not overwritten unless `-Overwrite` or `--overwrite` is passed.
- Conversion is local, except that the Spire backend may download its converter runtime on first use.
- `--debug` writes parsed XML that may contain document content; treat those files as sensitive when the source document is sensitive.

## Attribution

- The Spire backend follows the practical OFD conversion path used by [taurusxin/Ofd2Pdf](https://github.com/taurusxin/Ofd2Pdf).
- The `easyofd` fallback follows the base64 input pattern used by [gqx123/claude-skill-ofd2pdf](https://github.com/gqx123/claude-skill-ofd2pdf).
- Runtime dependencies are not vendored in this repository and remain under their own licenses.
- See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for dependency and licensing notes.

## License

MIT License. See [LICENSE](LICENSE).
