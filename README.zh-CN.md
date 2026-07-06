# OFD 转 PDF Codex Skill

[English](README.md)

这个仓库提供一个 Codex skill，用于把 OFD（Open Fixed-layout Document，GB/T 33190-2016）文件转换为 PDF。它可以由 Codex 调用，也可以直接在命令行里运行脚本。

Windows 环境下优先使用 Spire 后端：该路径参考了 [taurusxin/Ofd2Pdf](https://github.com/taurusxin/Ofd2Pdf) 的实用转换方式，通过 `Spire.Pdf.Conversion.OfdConverter` 直接渲染 OFD，通常比手工重排文本更适合表格和固定版式文档。仓库同时保留 `easyofd` Python 后端，用作备用转换和调试。

本仓库不内置 Spire.PDF、easyofd 或上游 Ofd2Pdf release 资产。这些运行时依赖仍适用各自的许可证和使用条款。

## 安装

把仓库克隆到 Codex skills 目录：

```powershell
git clone https://github.com/D2spacit0/ofd-to-pdf-skill.git "$env:USERPROFILE\.codex\skills\ofd-to-pdf"
```

然后让 Codex 使用这个 skill：

```text
Use $ofd-to-pdf to convert C:\path\document.ofd to PDF.
```

## 快速开始

如果你只是想在 Codex 里转换文件，可以直接把 OFD 文件路径发给 Codex，并说明使用 `$ofd-to-pdf`：

```text
Use $ofd-to-pdf to convert C:\path\input.ofd to C:\path\output.pdf.
```

转换完成后，建议至少确认三件事：PDF 能打开、页数符合预期、第一页或表格密集页的版式没有明显错位。

## 后端选择

Windows 上优先使用 Spire 后端。它走的是 [taurusxin/Ofd2Pdf](https://github.com/taurusxin/Ofd2Pdf) 这类直接渲染 OFD 的路径，更适合表格、固定版式和对页面还原度要求较高的文档。

如果 Spire 后端不可用，或者你需要调试解析过程，可以使用 Python `easyofd` 备用后端。它更适合排查问题和生成 XML 调试输出。

## 直接使用

### Windows Spire 后端

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File ".\scripts\ofd2pdf_spire.ps1" "C:\path\input.ofd" "C:\path\output.pdf" -Overwrite
```

首次使用时，如果本地没有 `Spire.Pdf.dll`，脚本会把 `taurusxin/Ofd2Pdf` 1.2 release 下载到 `%LOCALAPPDATA%\CodexOfd2Pdf\Ofd2Pdf_1.2`。该 release 资产可能包含第三方二进制文件；使用此后端前，请确认你的使用场景符合相关许可证。

### Python easyofd 备用后端

需要 Python 3.8 或更高版本，以及 `easyofd`。

检查依赖是否可用：

```powershell
python .\scripts\ofd2pdf.py --check
```

按需安装备用依赖：

```powershell
python -m pip install easyofd
```

转换 OFD 文件：

```powershell
python .\scripts\ofd2pdf.py "C:\path\input.ofd" "C:\path\output.pdf" --overwrite
```

输出解析 XML 以便排查问题：

```powershell
python .\scripts\ofd2pdf.py "C:\path\input.ofd" --debug
```

## 目录结构

```text
.
|-- SKILL.md
|-- agents/
|   `-- openai.yaml
`-- scripts/
    |-- ofd2pdf.py
    `-- ofd2pdf_spire.ps1
```

## 注意事项

- 不保证所有 OFD 文件都能 100% 保真转换。复杂版式、自定义字体、签章和表格建议人工抽检。
- Windows 上建议优先使用 Spire 后端，尤其是表格较多的文档。
- `easyofd` 后端适合作为备用方案，也适合生成调试 XML。
- 已存在的 PDF 不会被覆盖，除非显式传入 `-Overwrite` 或 `--overwrite`。
- 转换过程在本地执行，但 Spire 后端首次使用时可能会联网下载转换运行时。
- `--debug` 会写出解析后的 XML，可能包含原文档内容；如果源文件敏感，请把这些调试文件也当作敏感文件处理。

## 验证与故障排查

转换重要文件后，建议打开 PDF 抽检页面，尤其是第一页、表格页、签章页和最后一页。

如果看到字体相关 warning，例如字体表偏移异常，但 PDF 打开和显示正常，通常可以忽略。若看到 ASN.1 或 signature 相关 warning，可能表示签章或印章图片没有完整提取；正文内容仍可能已经成功转换，但签章页需要重点核对。

如果 `easyofd` 输出的版式不理想，可以优先尝试 Spire 后端；如果需要定位解析问题，再使用 `--debug` 生成 XML。

## 第三方许可

本仓库的 MIT License 只覆盖这个 skill 本身的文本和脚本，不覆盖 Spire.PDF、easyofd、Ofd2Pdf release 或其他第三方组件。

Spire.PDF 属于 e-iceblue 的产品。如果你使用 Spire 后端，需要自行确认你的使用场景符合 e-iceblue 的授权条款。`easyofd`、`taurusxin/Ofd2Pdf` 和 `gqx123/claude-skill-ofd2pdf` 的说明见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。

## 归因

- Spire 后端参考了 [taurusxin/Ofd2Pdf](https://github.com/taurusxin/Ofd2Pdf) 使用的 OFD 转 PDF 路径。
- `easyofd` 备用后端参考了 [gqx123/claude-skill-ofd2pdf](https://github.com/gqx123/claude-skill-ofd2pdf) 的 base64 输入模式。
- 本仓库不内置运行时依赖；相关依赖继续适用各自许可证。
- 依赖和授权说明见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。

## 许可证

MIT License。见 [LICENSE](LICENSE)。
