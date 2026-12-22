[CmdletBinding()]
param(
    [Parameter(Mandatory=$true)][string]$Root,
    [Parameter(Mandatory=$true)][string]$TestInstaller,
    [Parameter(Mandatory=$true)][string]$ReleaseInstaller
)
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName PresentationFramework,PresentationCore,WindowsBase,System.Xaml
$rootPath = [IO.Path]::GetFullPath($Root)
if (!(Test-Path -LiteralPath $rootPath -PathType Container)) { throw 'Crie uma pasta descartável primeiro.' }
$target = Join-Path $rootPath 'install'
$menu = Join-Path $rootPath 'menu'
$desktop = Join-Path $rootPath 'desktop'
if ((Test-Path -LiteralPath $target) -or (Test-Path -LiteralPath $menu) -or (Test-Path -LiteralPath $desktop)) {
    throw 'A pasta de teste precisa estar vazia.'
}
$test = [Reflection.Assembly]::LoadFrom([IO.Path]::GetFullPath($TestInstaller))
$release = [Reflection.Assembly]::LoadFrom([IO.Path]::GetFullPath($ReleaseInstaller))
if ($test.GetName().Version -ne $release.GetName().Version) { throw 'Versões diferentes.' }
$type = $test.GetType('Castaway.Setup', $true)
$ctor = [Array]::CreateInstance([object], 3)
$ctor.SetValue([string]$target, 0)
$ctor.SetValue([string]$menu, 1)
$ctor.SetValue([string]$desktop, 2)
$setup = [Activator]::CreateInstance($type, [Reflection.BindingFlags]'Instance,NonPublic', $null, $ctor, $null)
$apply = $type.GetMethod('Apply', [Reflection.BindingFlags]'Instance,NonPublic')
$argsApply = [Array]::CreateInstance([object], 1)
$argsApply.SetValue($false, 0)
$null = $apply.Invoke($setup, $argsApply)
$app = Join-Path $target 'app'
# Usa os bytes exatos do instalador final, mantendo atalhos e registro fora do perfil real.
foreach ($resource in $release.GetManifestResourceNames() | Where-Object { $_.StartsWith('payload/') }) {
    $relative = $resource.Substring(8)
    if ($relative -notmatch '\A[A-Za-z0-9_./-]+\z' -or $relative.Contains('..')) { throw 'Recurso inválido.' }
    $path = Join-Path $app $relative.Replace('/', '\')
    $null = [IO.Directory]::CreateDirectory([IO.Path]::GetDirectoryName($path))
    $inputStream = $release.GetManifestResourceStream($resource)
    try {
        $outputStream = [IO.File]::Open($path, [IO.FileMode]::Create)
        try { $inputStream.CopyTo($outputStream) } finally { $outputStream.Dispose() }
    } finally { $inputStream.Dispose() }
    $sha = [Security.Cryptography.SHA256]::Create()
    try {
        $inputStream = $release.GetManifestResourceStream($resource)
        try { $expected = [BitConverter]::ToString($sha.ComputeHash($inputStream)) } finally { $inputStream.Dispose() }
        $inputStream = [IO.File]::OpenRead($path)
        try { $actual = [BitConverter]::ToString($sha.ComputeHash($inputStream)) } finally { $inputStream.Dispose() }
        if ($actual -ne $expected) { throw "Recurso divergente: $relative" }
    } finally { $sha.Dispose() }
}
Write-Output "Instalação isolada validada em $app"
