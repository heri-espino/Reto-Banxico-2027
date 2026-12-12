# Instala las fuentes verificadas en el perfil Windows del usuario, no en el sistema.
$ErrorActionPreference = 'Stop'
$cache = Join-Path $env:USERPROFILE '.cache\retobanxico\poppins\7dc16b7de42db624b902f2292b68ed9e489e5053'
$dest = Join-Path $env:LOCALAPPDATA 'Microsoft\Windows\Fonts'
New-Item -ItemType Directory -Force $dest | Out-Null
$key = 'HKCU:\Software\Microsoft\Windows NT\CurrentVersion\Fonts'
if (-not (Test-Path $key)) { New-Item -Path $key | Out-Null }
$names = @{
    'Poppins-Regular.ttf' = 'Poppins Regular (TrueType)'
    'Poppins-Bold.ttf' = 'Poppins Bold (TrueType)'
    'Poppins-Italic.ttf' = 'Poppins Italic (TrueType)'
    'Poppins-BoldItalic.ttf' = 'Poppins Bold Italic (TrueType)'
}
Add-Type -TypeDefinition @'
using System;
using System.Runtime.InteropServices;
public static class RetoFonts {
    [DllImport("gdi32.dll", CharSet=CharSet.Unicode)]
    public static extern int AddFontResourceEx(string name, uint flags, IntPtr reserved);
}
'@
foreach ($name in $names.Keys) {
    $source = Join-Path $cache $name
    if (-not (Test-Path $source)) { throw "Missing verified font: $name" }
    $target = Join-Path $dest $name
    if (-not (Test-Path $target) -or (Get-FileHash $target).Hash -ne (Get-FileHash $source).Hash) {
        Copy-Item $source $target -Force
    }
    New-ItemProperty -Path $key -Name $names[$name] -Value $target -PropertyType String -Force | Out-Null
    [void][RetoFonts]::AddFontResourceEx($target, 0, [IntPtr]::Zero)
}
Write-Host 'Poppins installed for current Windows user.'
