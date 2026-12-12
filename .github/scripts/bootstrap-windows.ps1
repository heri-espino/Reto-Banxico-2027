# Bootstrap idempotente de Conda para runners Windows sin privilegios de administrador.
$ErrorActionPreference = 'Stop'
$ProgressPreference = 'SilentlyContinue'

$prefix = Join-Path $env:LOCALAPPDATA 'retobanxico-miniforge'
$candidates = @(
    $env:CONDA_EXE
    (Get-Command conda.exe -ErrorAction SilentlyContinue | Select-Object -First 1 -ExpandProperty Source)
    (Join-Path $env:USERPROFILE 'miniconda3\Scripts\conda.exe')
    (Join-Path $env:USERPROFILE 'miniforge3\Scripts\conda.exe')
    (Join-Path $env:USERPROFILE 'anaconda3\Scripts\conda.exe')
    (Join-Path $env:LOCALAPPDATA 'miniconda3\Scripts\conda.exe')
    (Join-Path $env:LOCALAPPDATA 'miniforge3\Scripts\conda.exe')
    (Join-Path $prefix 'Scripts\conda.exe')
)
$conda = $null
foreach ($candidate in ($candidates | Where-Object { $_ } | Select-Object -Unique)) {
    if (Test-Path -LiteralPath $candidate -PathType Leaf) {
        & $candidate --version
        if ($LASTEXITCODE -eq 0) {
            $conda = $candidate
            break
        }
    }
}
if (-not $conda) {
    # Nunca borrar ni sobrescribir una instalación ajena o incompleta.
    if ((Test-Path -LiteralPath $prefix) -and @(Get-ChildItem -LiteralPath $prefix -Force).Count -gt 0) {
        throw "El prefijo de respaldo no está vacío y no contiene Conda funcional: $prefix"
    }
    $version = '26.9.4-2'
    $url = "https://github.com/conda-forge/miniforge/releases/download/$version/Miniforge3-$version-Windows-x86_64.exe"
    $installer = Join-Path $env:RUNNER_TEMP "Miniforge3-$version.exe"
    [Net.ServicePointManager]::SecurityProtocol = [Net.ServicePointManager]::SecurityProtocol -bor [Net.SecurityProtocolType]::Tls12
    Invoke-WebRequest -UseBasicParsing -Uri $url -OutFile $installer
    $expected = '9d83983669bc5d3b5dd4c631454bf953c3caf4ac78b9c9ada9971e5b021d83c3'
    if ((Get-FileHash -LiteralPath $installer -Algorithm SHA256).Hash -ne $expected) {
        throw 'Huella SHA256 incorrecta del instalador Miniforge.'
    }
    $process = Start-Process -FilePath $installer -ArgumentList @('/InstallationType=JustMe', '/RegisterPython=0', '/AddToPath=0', '/S', "/D=$prefix") -Wait -PassThru
    if ($process.ExitCode -ne 0) { throw "Miniforge terminó con código $($process.ExitCode)." }
    $conda = Join-Path $prefix 'Scripts\conda.exe'
    if (-not (Test-Path -LiteralPath $conda)) { throw 'No se encontró el ejecutable instalado.' }
}
Write-Host "Conda seleccionado: $conda"

# No modificar base, perfiles de PowerShell ni otros entornos.
$env:CONDA_CHANNEL_PRIORITY = 'strict'
$env:CONDA_CHANNELS = 'conda-forge'
$env:CONDA_ALWAYS_YES = 'true'
$envList = & $conda env list --json
if ($LASTEXITCODE -ne 0) { throw 'No se pudieron consultar los entornos Conda.' }
$envs = ($envList | Out-String | ConvertFrom-Json).envs
$existing = @($envs | Where-Object { (Split-Path $_ -Leaf) -eq 'retobanxico' })
if ($existing.Count -gt 1) { throw 'Hay varios entornos retobanxico; resuelva la ambigüedad antes de continuar.' }
if ($existing.Count -eq 1) {
    & $conda env update --prefix $existing[0] --file environment.yml
} else {
    & $conda env create --name retobanxico --file environment.yml
}
if ($LASTEXITCODE -ne 0) { throw 'No se pudo preparar el entorno retobanxico.' }

# Resolver el prefijo real también después de crear el entorno.
$envList = & $conda env list --json
if ($LASTEXITCODE -ne 0) { throw 'No se pudieron consultar los entornos Conda.' }
$envs = ($envList | Out-String | ConvertFrom-Json).envs
$existing = @($envs | Where-Object { (Split-Path $_ -Leaf) -eq 'retobanxico' })
if ($existing.Count -ne 1) { throw 'No se pudo identificar un entorno retobanxico único.' }
$envPrefix = $existing[0]
& $conda run --prefix $envPrefix python --version
if ($LASTEXITCODE -ne 0) { throw 'No se pudo ejecutar Python en retobanxico.' }
[IO.File]::AppendAllText($env:GITHUB_ENV, "RETO_CONDA_EXE=$conda`nRETO_CONDA_PREFIX=$envPrefix`n", [Text.UTF8Encoding]::new($false))
