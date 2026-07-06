# Third-Party Notices

This repository contains a Codex skill plus small wrapper scripts. It does not vendor or redistribute Spire.PDF, easyofd, or upstream release archives.

## taurusxin/Ofd2Pdf

- Project: [taurusxin/Ofd2Pdf](https://github.com/taurusxin/Ofd2Pdf)
- License shown by the upstream project: MIT.
- Usage in this repository: `scripts/ofd2pdf_spire.ps1` can download the upstream `Ofd2Pdf` 1.2 release asset at runtime when `Spire.Pdf.dll` is not already available locally.

The upstream release asset may include third-party binaries. The MIT license of the upstream repository does not necessarily grant rights to every included third-party component.

## Spire.PDF

- Product: Spire.PDF by e-iceblue.
- NuGet package: https://www.nuget.org/packages/Spire.PDF/
- Licensing information: https://www.e-iceblue.com/Tutorials/Licensing/License-Agreement.html

This repository does not grant a Spire.PDF license. If you use the Spire backend, you are responsible for confirming that your use of Spire.PDF and any downloaded binaries complies with e-iceblue's license terms.

## easyofd

- Project/package: https://pypi.org/project/easyofd/
- License shown by PyPI metadata: Apache Software License.
- Usage in this repository: optional Python fallback dependency installed by the user with `python -m pip install easyofd`.

## gqx123/claude-skill-ofd2pdf

- Project: [gqx123/claude-skill-ofd2pdf](https://github.com/gqx123/claude-skill-ofd2pdf)
- License shown by the upstream project: MIT.
- Usage in this repository: the Python fallback script follows the base64 input pattern used by that project.
