[CmdletBinding()]
param(
    [Parameter(Mandatory=$true)][string]$TestRoot,
    [Parameter(Mandatory=$true)][string]$Installer,
    [string]$InstalledApp,
    [switch]$Junction
)
$ErrorActionPreference = 'Stop'
Add-Type -Path (Join-Path $PSScriptRoot '..\launcher\PathGuard.cs')
$test = Join-Path ([IO.Path]::GetFullPath($TestRoot)) ('security-' + [guid]::NewGuid().ToString('N').Substring(0,8))
[Castaway.PathGuard]::EnsureDirectory($test)
$file = Join-Path $test 'canario.txt'
[IO.File]::WriteAllText($file, 'teste descartavel')
[Castaway.PathGuard]::CheckTree($test)

function Assert-GuardRejects([scriptblock]$Check) {
    $rejected = $false
    try { & $Check } catch { $rejected = $true }
    if (!$rejected) { throw 'A proteção aceitou um caminho inseguro.' }
}

$original = Get-Acl -LiteralPath $file
try {
    $unsafe = Get-Acl -LiteralPath $file
    $everyone = [Security.Principal.SecurityIdentifier]::new('S-1-1-0')
    $rule = [Security.AccessControl.FileSystemAccessRule]::new($everyone,
        [Security.AccessControl.FileSystemRights]::Write, [Security.AccessControl.AccessControlType]::Allow)
    $unsafe.AddAccessRule($rule)
    Set-Acl -LiteralPath $file -AclObject $unsafe
    Assert-GuardRejects { [Castaway.PathGuard]::CheckTree($test) }
} finally { Set-Acl -LiteralPath $file -AclObject $original }

# O Python usa OWNER RIGHTS em diretórios temporários privados no Windows.
$private = Join-Path $test 'private-temp'
$null = [IO.Directory]::CreateDirectory($private)
$privateAcl = [Security.AccessControl.DirectorySecurity]::new()
$privateAcl.SetAccessRuleProtection($true, $false)
foreach ($sid in @('S-1-3-4','S-1-5-18','S-1-5-32-544')) {
    $rule = [Security.AccessControl.FileSystemAccessRule]::new(
        [Security.Principal.SecurityIdentifier]::new($sid), 'FullControl',
        'ContainerInherit,ObjectInherit', 'None', 'Allow')
    $privateAcl.AddAccessRule($rule)
}
Set-Acl -LiteralPath $private -AclObject $privateAcl
[Castaway.PathGuard]::CheckTree($private)

$engine = Join-Path $test 'engine'
[Castaway.PathGuard]::EnsureDirectory($engine)
$binary = Join-Path $engine 'teste.dll'
[IO.File]::WriteAllText($binary, 'versao original')
$before = [Castaway.PathGuard]::Fingerprint($engine)
[IO.File]::WriteAllText($binary, 'versao alterada')
if ([Castaway.PathGuard]::Fingerprint($engine) -eq $before) { throw 'Alteração de código não detectada.' }
$before = [Castaway.PathGuard]::Fingerprint($engine)
[IO.File]::WriteAllText((Join-Path $engine 'novo.ps1'), 'teste')
if ([Castaway.PathGuard]::Fingerprint($engine) -eq $before) { throw 'Arquivo de código adicional não detectado.' }
foreach ($relative in @('build\native-castaway','tools\portable\python','tools\portable\llvm-mingw','scripts','games\castaway')) {
    [Castaway.PathGuard]::EnsureDirectory((Join-Path $engine $relative))
}
$runtimeFile = Join-Path $engine 'build\native-castaway\ps2run.exe'
[IO.File]::WriteAllText($runtimeFile, 'original')
$runtimeHash = [Castaway.PathGuard]::RuntimeFingerprint($engine)
[IO.File]::WriteAllText($runtimeFile, 'alterado')
if ([Castaway.PathGuard]::RuntimeFingerprint($engine) -eq $runtimeHash) { throw 'Runtime alterado não detectado.' }
$staticHash = [Castaway.PathGuard]::EngineFingerprint($engine)
$liveHash = [Castaway.PathGuard]::LiveFingerprint($engine)
$liveDir = Join-Path $engine 'games\castaway\vu1-live'
[Castaway.PathGuard]::EnsureDirectory($liveDir)
[IO.File]::WriteAllText((Join-Path $liveDir 'generated.dll'), 'teste')
if ([Castaway.PathGuard]::EngineFingerprint($engine) -ne $staticHash) { throw 'Cache alterou a impressão estática.' }
if ([Castaway.PathGuard]::LiveFingerprint($engine) -eq $liveHash) { throw 'Cache alterado não detectado.' }
$runtimeHash = [Castaway.PathGuard]::RuntimeFingerprint($engine)
[IO.File]::WriteAllText((Join-Path $engine 'tools\portable\llvm-mingw\clang.exe'), 'alterado')
if ([Castaway.PathGuard]::RuntimeFingerprint($engine) -eq $runtimeHash) { throw 'Compilador alterado não detectado.' }

if ($InstalledApp) {
    [Castaway.PathGuard]::CheckTree($InstalledApp)
    $fixture = Join-Path $test 'fixture'
    [Castaway.PathGuard]::EnsureDirectory($fixture)
    Copy-Item -LiteralPath $InstalledApp -Destination (Join-Path $fixture 'app') -Recurse
    $app = Join-Path $fixture 'app'
    $script = Join-Path $app 'scripts\castaway.ps1'
    $launcher = [Reflection.Assembly]::LoadFrom((Join-Path $app 'Castaway.exe'))
    $rejected = $false
    $verify = $launcher.GetType('Castaway.Launcher').GetMethod('VerifyPayload', [Reflection.BindingFlags]'NonPublic,Static')
    $arguments = [Array]::CreateInstance([object], 2)
    $arguments.SetValue([string]$app, 0)
    $arguments.SetValue($true, 1)
    $null = $verify.Invoke($null, $arguments)
    [IO.File]::AppendAllText($script, "`n# alteracao de teste")
    try { $null = $verify.Invoke($null, $arguments) }
    catch { $rejected = $_.Exception.ToString().Contains('Arquivo do launcher alterado') }
    if (!$rejected) { throw 'O launcher não recusou o script adulterado.' }

    $integration = Join-Path $test 'integration'
    [Castaway.PathGuard]::EnsureDirectory($integration)
    $installed = Join-Path $integration 'app'
    Copy-Item -LiteralPath $InstalledApp -Destination $installed -Recurse
    $iso = Join-Path $integration 'teste.iso'
    [IO.File]::WriteAllText($iso, 'imagem descartavel')
    $profile = Join-Path $installed 'config\SLUS-21664.json'
    $config = Get-Content -LiteralPath $profile -Raw | ConvertFrom-Json
    $config.isoBytes = (Get-Item -LiteralPath $iso).Length
    $config.isoSha256 = (Get-FileHash -LiteralPath $iso -Algorithm SHA256).Hash
    [IO.File]::WriteAllText($profile, ($config | ConvertTo-Json))
    $work = Join-Path $integration 'local-seguro'
    $engine = Join-Path $work 'ps2-native-recomp-main'
    foreach ($relative in @('build\native-castaway','tools\portable\python','tools\portable\llvm-mingw','scripts','games\castaway')) {
        [Castaway.PathGuard]::EnsureDirectory((Join-Path $engine $relative))
    }
    [IO.File]::WriteAllText((Join-Path $engine 'build\native-castaway\ps2run.exe'), 'nao executar')
    [IO.File]::WriteAllText((Join-Path $work 'workspace-security-v1.txt'), '1')
    [IO.File]::WriteAllText((Join-Path $work 'runtime-integrity.sha256'), ('0' * 64))
    $previous = $ErrorActionPreference
    try {
        $ErrorActionPreference = 'Continue'
        $output = & "$env:SystemRoot\System32\WindowsPowerShell\v1.0\powershell.exe" -NoProfile -ExecutionPolicy Bypass -File (Join-Path $installed 'scripts\castaway.ps1') -Action Play -Iso $iso 2>&1
        $exit = $LASTEXITCODE
    } finally { $ErrorActionPreference = $previous }
    if (!$exit -or !($output -join ' ').Contains('Integridade do ambiente')) {
        throw 'O script não recusou o runtime alterado.'
    }
}

if ($Junction) {
    $app = Join-Path $test 'app'
    $outside = Join-Path $test 'fora'
    [Castaway.PathGuard]::EnsureDirectory($app)
    [Castaway.PathGuard]::EnsureDirectory($outside)
    $sentinel = Join-Path $outside 'castaway.ps1'
    [IO.File]::WriteAllText($sentinel, 'teste descartavel')
    $link = New-Item -ItemType Junction -Path (Join-Path $app 'scripts') -Target $outside
    try {
        Assert-GuardRejects { [Castaway.PathGuard]::CheckTree($app) }
        $assembly = [Reflection.Assembly]::LoadFrom([IO.Path]::GetFullPath($Installer))
        $clean = $assembly.GetType('Castaway.Setup').GetMethod('Clean', [Reflection.BindingFlags]'NonPublic,Static')
        $arguments = [Array]::CreateInstance([object], 1)
        $arguments.SetValue([string]$app, 0)
        Assert-GuardRejects { $null = $clean.Invoke($null, $arguments) }
        if (!(Test-Path -LiteralPath $sentinel)) { throw 'O arquivo-canário foi removido.' }
    } finally { [IO.Directory]::Delete((Join-Path $app 'scripts')) }
}
Write-Output "Testes de segurança aprovados. Pasta descartável $test"
