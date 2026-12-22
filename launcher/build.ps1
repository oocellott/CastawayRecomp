[CmdletBinding()]
param([switch]$TestBuild)
$ErrorActionPreference = 'Stop'
$project = Split-Path -Parent $PSScriptRoot
$net = Join-Path $env:WINDIR 'Microsoft.NET\Framework64\v4.0.30319'
$csc = Join-Path $net 'csc.exe'
if (!(Test-Path -LiteralPath $csc)) { throw 'Instale o .NET Framework 4.8 para criar o launcher.' }
$out = Join-Path $project 'Castaway.exe'
$sources = @("$PSScriptRoot\Launcher.cs","$PSScriptRoot\Updates.cs","$PSScriptRoot\Version.cs","$PSScriptRoot\PathGuard.cs")
$flags = @('/target:winexe','/nologo','/platform:x64','/optimize+','/codepage:65001')
if ($TestBuild) {
    $out = Join-Path $project 'Castaway.Tests.exe'
    $flags += '/define:LAUNCHER_TEST'
    $sources += "$project\tests\LauncherTests.cs"
}
foreach ($lib in 'PresentationCore','PresentationFramework','WindowsBase') {
    $flags += "/reference:$net\WPF\$lib.dll"
}
$flags += @("/reference:$net\System.Xaml.dll","/reference:$net\System.Web.Extensions.dll","/reference:System.Net.Http.dll")
$flags += @("/resource:$PSScriptRoot\Launcher.xaml,Launcher.xaml","/resource:$PSScriptRoot\Ilha.png,Ilha.png")
$icon = Join-Path $PSScriptRoot 'Castaway.ico'
$manifest = [IO.Path]::GetTempFileName()
try {
    $protected = @('config/SLUS-21664.json','config/entries.txt','idiomas/pt-BR.json',
        'scripts/castaway.ps1','scripts/runtime.py','scripts/disc_cache.inc','scripts/locale.inc','scripts/hud.inc','scripts/idiomas.py',
        'scripts/interface.py','scripts/interface-edits.json','scripts/metrics.inc',
        'tests/boot.py','tests/bench.py','tests/transicoes.py')
    $lines = foreach ($file in $protected) {
        $hash = (Get-FileHash -LiteralPath (Join-Path $project $file) -Algorithm SHA256).Hash
        "$hash|$file"
    }
    $guardHash = (Get-FileHash -LiteralPath "$PSScriptRoot\PathGuard.cs" -Algorithm SHA256).Hash
    $lines += "$guardHash|scripts/PathGuard.cs"
    [IO.File]::WriteAllLines($manifest, $lines, [Text.UTF8Encoding]::new($false))
    $flags += "/resource:$manifest,Payload.sha256"
    & $csc @flags "/win32icon:$icon" "/out:$out" @sources
    if ($LASTEXITCODE -ne 0) { throw 'Falha ao compilar o launcher. Confira se ele foi fechado.' }
} finally { [IO.File]::Delete($manifest) }
Write-Host "Launcher pronto em $out"
