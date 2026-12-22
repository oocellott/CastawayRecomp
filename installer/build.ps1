[CmdletBinding()]
param([switch]$TestBuild)
$ErrorActionPreference = 'Stop'
$project = Split-Path -Parent $PSScriptRoot
$net = Join-Path $env:WINDIR 'Microsoft.NET\Framework64\v4.0.30319'
& "$project\launcher\build.ps1"
$files = @('Castaway.exe','config/SLUS-21664.json','config/entries.txt','idiomas/pt-BR.json',
    'scripts/castaway.ps1','scripts/runtime.py','scripts/disc_cache.inc','scripts/locale.inc','scripts/hud.inc','scripts/idiomas.py',
    'scripts/interface.py','scripts/interface-edits.json','scripts/metrics.inc',
    'tests/boot.py','tests/bench.py','tests/transicoes.py')
$flags = @('/target:winexe','/nologo','/platform:x64','/optimize+','/codepage:65001',
    "/win32icon:$project\launcher\Castaway.ico","/resource:$project\launcher\Ilha.png,Ilha.png",
    "/resource:$PSScriptRoot\Setup.xaml,Setup.xaml","/reference:$net\System.Xaml.dll","/reference:System.Windows.Forms.dll")
foreach ($lib in 'PresentationCore','PresentationFramework','WindowsBase') {
    $flags += "/reference:$net\WPF\$lib.dll"
}
foreach ($file in $files) {
    $flags += "/resource:$project\$file,payload/$file"
}
$flags += "/resource:$project\launcher\PathGuard.cs,payload/scripts/PathGuard.cs"
$out = Join-Path $project 'dist'
$null = New-Item -ItemType Directory -Force -Path $out
$exe = Join-Path $out 'Castaway-Setup.exe'
if ($TestBuild) {
    $flags += '/define:SETUP_TEST'
    $exe = Join-Path $out 'Setup.Tests.exe'
    $fixture = Join-Path $out 'OldLauncher.Tests.exe'
    & "$net\csc.exe" /nologo /target:winexe "/out:$fixture" "$project\tests\OldLauncher.cs"
    if ($LASTEXITCODE) { throw 'Falha ao criar a versão de teste.' }
    $flags += "/resource:$fixture,OldLauncher.Tests.exe"
}
& "$net\csc.exe" @flags "/out:$exe" "$PSScriptRoot\Setup.cs" "$project\launcher\Version.cs" "$project\launcher\PathGuard.cs"
if ($LASTEXITCODE) { throw 'Falha ao criar instalador.' }
Write-Host "Instalador $exe"
