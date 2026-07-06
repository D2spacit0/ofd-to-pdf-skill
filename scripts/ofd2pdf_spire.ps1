[CmdletBinding()]
param(
    [Parameter(Mandatory = $true, Position = 0)]
    [string]$InputPath,

    [Parameter(Position = 1)]
    [string]$OutputPath = "",

    [switch]$Overwrite,

    [string]$SpirePdfDll = "",

    [string]$ToolRoot = (Join-Path $env:LOCALAPPDATA "CodexOfd2Pdf\Ofd2Pdf_1.2")
)

$ErrorActionPreference = "Stop"

function Resolve-OutputPath {
    param([string]$InputFullPath, [string]$OutputArg)

    if ([string]::IsNullOrWhiteSpace($OutputArg)) {
        return [System.IO.Path]::ChangeExtension($InputFullPath, ".pdf")
    }

    $candidate = $OutputArg
    if (Test-Path -LiteralPath $candidate -PathType Container) {
        $name = [System.IO.Path]::GetFileNameWithoutExtension($InputFullPath) + ".pdf"
        return [System.IO.Path]::GetFullPath((Join-Path $candidate $name))
    }

    if ([System.IO.Path]::GetExtension($candidate).ToLowerInvariant() -ne ".pdf") {
        $candidate = [System.IO.Path]::ChangeExtension($candidate, ".pdf")
    }

    return [System.IO.Path]::GetFullPath($candidate)
}

function Install-Ofd2PdfRelease {
    param([string]$Root)

    $dllPath = Join-Path $Root "Spire.Pdf.dll"
    if (Test-Path -LiteralPath $dllPath) {
        return $dllPath
    }

    New-Item -ItemType Directory -Force -Path $Root | Out-Null
    $zipPath = Join-Path $Root "Ofd2Pdf_1.2.zip"
    $assetUrl = "https://api.github.com/repos/taurusxin/Ofd2Pdf/releases/assets/130436219"
    $headers = @{
        Accept = "application/octet-stream"
        "User-Agent" = "Codex"
    }

    Invoke-WebRequest -Uri $assetUrl -Headers $headers -OutFile $zipPath -MaximumRedirection 10 -TimeoutSec 120
    Expand-Archive -LiteralPath $zipPath -DestinationPath $Root -Force

    if (-not (Test-Path -LiteralPath $dllPath)) {
        throw "Spire.Pdf.dll was not found after extracting Ofd2Pdf release to $Root"
    }

    return $dllPath
}

$inputFull = (Resolve-Path -LiteralPath $InputPath).ProviderPath
if ([System.IO.Path]::GetExtension($inputFull).ToLowerInvariant() -ne ".ofd") {
    throw "Input file must have .ofd extension: $inputFull"
}

$outputFull = Resolve-OutputPath -InputFullPath $inputFull -OutputArg $OutputPath
if ((Test-Path -LiteralPath $outputFull) -and -not $Overwrite) {
    throw "Output PDF already exists: $outputFull. Pass -Overwrite to replace it."
}

$outputDir = [System.IO.Path]::GetDirectoryName($outputFull)
if (-not [string]::IsNullOrWhiteSpace($outputDir)) {
    New-Item -ItemType Directory -Force -Path $outputDir | Out-Null
}

$dllFull = if ([string]::IsNullOrWhiteSpace($SpirePdfDll)) {
    Install-Ofd2PdfRelease -Root $ToolRoot
} else {
    (Resolve-Path -LiteralPath $SpirePdfDll).ProviderPath
}

Add-Type -Path $dllFull
$converter = New-Object Spire.Pdf.Conversion.OfdConverter($inputFull)
$converter.ToPdf($outputFull)

if (-not (Test-Path -LiteralPath $outputFull)) {
    throw "Conversion finished without creating output PDF: $outputFull"
}

$item = Get-Item -LiteralPath $outputFull
if ($item.Length -le 0) {
    throw "Output PDF is empty: $outputFull"
}

[pscustomobject]@{
    Input = $inputFull
    Output = $outputFull
    Bytes = $item.Length
    Backend = "Spire.PDF via taurusxin/Ofd2Pdf"
}
