[CmdletBinding()]
param(
    [Parameter(Position=0)][string]$Iso,
    [ValidateSet('Check','Build','Prepare','Test','Play','WindowTest')][string]$Action = 'Check',
    [ValidateRange(1,64)][int]$Jobs = 8,
    [ValidateRange(60,100000)][int]$Frames = 2400,
    [string]$WorkDir,
    [switch]$Ilha,
    [switch]$Desempenho,
    [switch]$Transicoes,
    [ValidateSet('Auto','Iso','Ram')][string]$Leitura = 'Auto',
    [ValidateRange(1,4)][int]$Escala,
    [switch]$TelaCheia,
    [ValidateSet('en-US','pt-PT','pt-BR')][string]$Idioma = 'en-US',
    [ValidateRange(1,3)][int]$Repeticoes = 1,
    [ValidateSet('Auto','Original','Vulkan')][string]$Video = 'Auto'
)
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
$prepareOnly = $Action -eq 'Prepare'
if ($prepareOnly) { $Action = 'Build' }
# Use a little CPU oversubscription for the C++ build, capped by installed RAM.
# Keep an explicit -Jobs value authoritative for machines where the user knows a better limit.
if ($Action -eq 'Build' -and !$PSBoundParameters.ContainsKey('Jobs')) {
    $cpuWorkers = [Math]::Min(16, [Math]::Max(4, [Environment]::ProcessorCount + 4))
    $memoryWorkers = 8
    try {
        $memoryBytes = (Get-CimInstance -ClassName Win32_ComputerSystem -ErrorAction Stop).TotalPhysicalMemory
        if ($memoryBytes -gt 0) {
            $memoryWorkers = [Math]::Min(16, [Math]::Max(4, [int][Math]::Floor($memoryBytes / 1GB)))
        }
    } catch { }
    $Jobs = [Math]::Min($cpuWorkers, $memoryWorkers)
}
Remove-Item Env:\CASTAWAY_TEXT -ErrorAction SilentlyContinue
# Evita que opções herdadas redirecionem o compilador ou os caches do runtime.
foreach ($variable in @('PS2_VU_CXX','CXX','CC','CPATH','CPLUS_INCLUDE_PATH','C_INCLUDE_PATH','LIBRARY_PATH','INCLUDE','LIB','CXXFLAGS','CPPFLAGS','LDFLAGS','PS2_VU_LIVE','PS2_EE_LIVE','PS2_IOP_LIVE')) {
    Remove-Item -LiteralPath "Env:\$variable" -ErrorAction SilentlyContinue
}
if ($PSBoundParameters.ContainsKey('Escala')) {
    # Só afeta este processo. As opções manuais do Jogar.cmd continuam disponíveis.
    [Console]::OutputEncoding = [Text.UTF8Encoding]::new($false)
    $env:PS2_SCALE = "$Escala"
    Remove-Item Env:\PS2_NO_LIMIT -ErrorAction SilentlyContinue
}
if (($Ilha -and $Desempenho) -or ($Transicoes -and ($Ilha -or $Desempenho))) {
    throw 'Escolha apenas um roteiro de teste por vez.'
}
if (($Ilha -or $Desempenho -or $Transicoes) -and $Action -ne 'Test') { throw 'Use estes parâmetros com Testar.cmd.' }
function Get-CastawaySha256([string]$Path) {
    $sha = [Security.Cryptography.SHA256]::Create()
    try {
        $fileStream = [IO.File]::OpenRead($Path)
        try { return [BitConverter]::ToString($sha.ComputeHash($fileStream)).Replace('-', '') }
        finally { $fileStream.Dispose() }
    } finally { $sha.Dispose() }
}
$project = Split-Path -Parent $PSScriptRoot
$installedMode = Test-Path -LiteralPath (Join-Path $project 'installed.txt')
    if ($installedMode) {
        Add-Type -Path (Join-Path $PSScriptRoot 'PathGuard.cs')
        [Castaway.PathGuard]::CheckTree($project)
        $secureWork = [IO.Path]::GetFullPath((Join-Path (Split-Path -Parent $project) 'local-seguro'))
    } else {
        Add-Type -Path (Join-Path $project 'launcher\PathGuard.cs')
        foreach ($part in @('scripts','config','idiomas','launcher')) { [Castaway.PathGuard]::CheckTree((Join-Path $project $part)) }
        if ($Action -eq 'Test') { [Castaway.PathGuard]::CheckTree((Join-Path $project 'tests')) }
        $secureWork = if ($WorkDir) { [IO.Path]::GetFullPath($WorkDir) } else {
            [IO.Path]::GetFullPath((Join-Path $project 'local-seguro'))
        }
    }
    if ($installedMode -and $WorkDir -and ![string]::Equals([IO.Path]::GetFullPath($WorkDir).TrimEnd([IO.Path]::DirectorySeparatorChar), $secureWork,
        [StringComparison]::OrdinalIgnoreCase)) {
        throw 'A instalação usa somente a pasta de trabalho privada.'
    }
    [Castaway.PathGuard]::EnsureDirectory($secureWork)
    [Castaway.PathGuard]::CheckWorkspace($secureWork)
    $workspaceMarker = Join-Path $secureWork 'workspace-security-v1.txt'
    if (!(Test-Path -LiteralPath $workspaceMarker)) {
        if (Test-Path -LiteralPath (Join-Path $secureWork 'ps2-native-recomp-main')) {
            throw 'Ambiente antigo sem verificação. Escolha uma nova pasta privada com -WorkDir.'
        }
        [IO.File]::WriteAllText($workspaceMarker, '1')
    } elseif ((Get-Content -LiteralPath $workspaceMarker -Raw).Trim() -ne '1') {
        throw 'Marcador de segurança inválido. Preserve os dados e escolha outra pasta privada.'
    }
    $WorkDir = $secureWork
$profileData = Get-Content -LiteralPath (Join-Path $project 'config\SLUS-21664.json') -Raw | ConvertFrom-Json
$cache = [IO.Path]::GetFullPath($WorkDir)
$state = Join-Path $cache 'castaway.local.json'
$engine = Join-Path $cache 'ps2-native-recomp-main'
$tools = Join-Path $engine 'tools\portable'
$game = Join-Path $engine 'games\castaway'
$exe = Join-Path $engine 'build\native-castaway\ps2run.exe'
$elf = Join-Path $game 'disc\SLUS_216.64'
$old = $null
if (Test-Path -LiteralPath $state) { $old = Get-Content -LiteralPath $state -Raw | ConvertFrom-Json }
if (!$Iso -and $old) { $Iso = $old.iso }
if (!$Iso) { throw 'Arraste a sua ISO para Compilar.cmd ou informe -Iso "caminho\jogo.iso".' }
$file = Get-Item -LiteralPath $Iso
if ($file.PSIsContainer -or $file.Extension -ne '.iso' -or $file.Length -ne $profileData.isoBytes) {
    throw 'Imagem incompatível. Este perfil aceita somente a ISO SLUS_216.64 de 4627333120 bytes.'
}
$source = $file.FullName
$stamp = $file.LastWriteTimeUtc.Ticks.ToString()
if ($Action -in 'Build','Check' -or !$old -or $old.iso -ne $source -or $old.timestamp -ne $stamp -or $old.sha256 -ne $profileData.isoSha256) {
    Write-Host 'Conferindo SHA-256 da ISO...'
    $hash = Get-CastawaySha256 $source
    if ($hash -ne $profileData.isoSha256) { throw 'Hash da ISO diferente do perfil. Verifique a edição do disco.' }
    $null = New-Item -ItemType Directory -Force -Path $cache
    [pscustomobject]@{iso=$source; timestamp=$stamp; sha256=$hash} | ConvertTo-Json | Set-Content -Encoding UTF8 -LiteralPath $state
}
Write-Host "Disco $($profileData.serial) | $source"
if ($Action -eq 'Check') { Write-Host 'ISO validada.'; exit 0 }
# A preferência é local. Uma instalação nova preserva a ordem padrão do runtime.
$videoPrefs = Join-Path $cache 'video.local.json'
if ($Video -eq 'Auto' -and (Test-Path -LiteralPath $videoPrefs)) {
    try {
        $value = (Get-Content -LiteralPath $videoPrefs -Raw | ConvertFrom-Json).profile
        if ($value -eq 'vulkan16') { $Video = 'Vulkan' }
        elseif ($value -ne 'original') { throw 'Perfil desconhecido' }
    } catch { Write-Warning 'Preferência local de vídeo inválida. Usando o perfil original.' }
}
$env:CASTAWAY_PROFILE = if ($Video -eq 'Vulkan') { 'vulkan16' } else { 'original' }
$discPrefs = Join-Path $cache 'leitura.local.json'
if ($Leitura -eq 'Auto' -and $Action -eq 'Play' -and (Test-Path -LiteralPath $discPrefs)) {
    try {
        $choice = (Get-Content -LiteralPath $discPrefs -Raw | ConvertFrom-Json).leitura
        if ($choice -eq 'ram') { $Leitura = 'Ram' }
        elseif ($choice -ne 'iso') { throw 'Leitura desconhecida' }
    } catch { Write-Warning 'Preferência de leitura inválida. Usando a ISO diretamente.' }
}
$env:CASTAWAY_DISC = if ($Leitura -eq 'Ram') { 'ram' } else { 'iso' }
if ($Video -eq 'Original') {
    Remove-Item Env:\PS2_GPU_BACKEND,Env:\PS2_TILE -ErrorAction SilentlyContinue
}
$lockFile = Join-Path $cache 'build.lock'
try {
    # O processo mantém o arquivo aberto até a saída. O Windows libera o bloqueio até em caso de falha.
    $buildLock = [IO.File]::Open($lockFile,'OpenOrCreate','ReadWrite','None')
} catch { throw "Conflito de compilação ou acesso negado em $lockFile. $($_.Exception.Message)" }
$sequence = @('--press','1080:start:15','--press','1380:cross:8','--press','1740:cross:8','--press','2040:cross:8')

function Assert-ExitCode([string]$Step) {
    if ($Step -eq 'Execução' -and $LASTEXITCODE -eq 3) {
        throw "O jogo parou inesperadamente. Consulte o fim do log em $save\logs. Para testar o perfil anterior, use Jogar.cmd -Video Original."
    }
    if ($LASTEXITCODE -ne 0) { throw "$Step falhou (código $LASTEXITCODE)." }
}
function Write-CompileProgress([int]$Percent) {
    $Percent = [Math]::Min(100, [Math]::Max(0, $Percent))
    if ($Percent -gt $script:compilePercent) {
        $script:compilePercent = $Percent
        Write-Host "[progress] $Percent"
    }
}
function Invoke-ProgressCommand([string]$Program, [string[]]$Arguments) {
    & $Program @Arguments | ForEach-Object {
        $line = [string]$_
        Write-Host $line
        if ($line -match '^== \[(\d+)/6\]') {
            $script:compileStage = [int]$Matches[1]
            $stageLabels = @(
                'Lendo arquivos da ISO',
                'Preparando o executável do jogo',
                'Traduzindo o código do jogo',
                'Explorando o início do jogo',
                'Preparando programas vetoriais',
                'Compilando o executável para Windows'
            )
            Write-Host "[setup] $($stageLabels[$script:compileStage - 1])…"
            Write-CompileProgress (20 + ($script:compileStage - 1) * 12)
        } elseif ($line -match '^\[port\] testing round (\d+) of at most (\d+)') {
            $round = [int]$Matches[1]
            $rounds = [int]$Matches[2]
            Write-Host "[setup] Explorando a inicialização (rodada $round/$rounds)…"
        } elseif ($line -match '\[(\d+)/(\d+)\]' -and [int]$Matches[2] -gt 0) {
            $fraction = [double]$Matches[1] / [double]$Matches[2]
            if ($script:compileStage -eq 6) { Write-CompileProgress ([int](80 + 14 * $fraction)) }
            elseif ($script:compileStage -eq 5) { Write-CompileProgress ([int](68 + 10 * $fraction)) }
            elseif ($script:compileStage -eq 4) { Write-CompileProgress ([int](56 + 10 * $fraction)) }
            elseif ($script:compileStage -eq 0) { Write-CompileProgress ([int](10 + 9 * $fraction)) }
        }
    }
    if ($LASTEXITCODE -ne 0) { throw "Compilação falhou (código $LASTEXITCODE)." }
}
function Install-Engine {
    $revision = $profileData.upstream
    $zip = Join-Path $cache 'pinned.zip'
    if (!(Test-Path -LiteralPath $zip)) {
        & (Join-Path ([Environment]::SystemDirectory) 'curl.exe') -fLsS --retry 2 "https://codeload.github.com/exoteric33/ps2-native-recomp/zip/$revision" -o "$zip.part"
        Assert-ExitCode 'Download do recompilador'
        if ((Get-CastawaySha256 "$zip.part") -ne $profileData.archiveSha256) { throw 'Download do recompilador incompleto.' }
        Move-Item -LiteralPath "$zip.part" -Destination $zip
    }
    if ((Get-CastawaySha256 $zip) -ne $profileData.archiveSha256) {
        throw 'O pacote do recompilador diverge do SHA-256 registrado. Confira a origem do ZIP.'
    }
    if (!(Test-Path -LiteralPath $engine)) {
        $null = New-Item -ItemType Directory -Path $engine
        & (Join-Path ([Environment]::SystemDirectory) 'tar.exe') -xf $zip --strip-components 1 -C $engine
        Assert-ExitCode 'Extração do recompilador'
    }
    if (!(Test-Path -LiteralPath "$engine\scripts\port.sh")) { throw 'Pasta do recompilador incompleta.' }
    # O PowerShell 5 pode falhar ao carregar Get-FileHash automaticamente.
    # Importe o módulo do Windows antes de executar o instalador da ferramenta.
    $env:CASTAWAY_PORTABLE_SCRIPT = Join-Path $engine 'scripts\portable.ps1'
    $bootstrap = 'Import-Module "$PSHOME\Modules\Microsoft.PowerShell.Utility\Microsoft.PowerShell.Utility.psd1" -ErrorAction Stop; & $env:CASTAWAY_PORTABLE_SCRIPT; if (!$?) { exit 1 }; exit 0'
    $encoded = [Convert]::ToBase64String([Text.Encoding]::Unicode.GetBytes($bootstrap))
    try {
        & (Join-Path ([Environment]::SystemDirectory) 'WindowsPowerShell\v1.0\powershell.exe') -NoProfile -NonInteractive -ExecutionPolicy Bypass -EncodedCommand $encoded
    } finally { Remove-Item Env:\CASTAWAY_PORTABLE_SCRIPT -ErrorAction SilentlyContinue }
    Assert-ExitCode 'Configuração do compilador'
    & "$tools\python\python.exe" -B -X utf8 -I "$project\scripts\runtime.py" $engine
    Assert-ExitCode 'Ajustes do runtime'
    & "$tools\python\python.exe" -B -X utf8 -I "$project\scripts\interface.py" $engine
    Assert-ExitCode 'Interface do runtime'
}
if (Test-Path -LiteralPath $engine) {
    $fingerprintFile = Join-Path $cache $(if ($Action -eq 'Build') { 'engine-integrity.sha256' } else { 'runtime-integrity.sha256' })
    $valid = $false
    if (Test-Path -LiteralPath $fingerprintFile) {
        $expected = (Get-Content -LiteralPath $fingerprintFile -Raw).Trim()
        if ($expected -match '\A[0-9A-Fa-f]{64}\z') {
            try {
                $actual = if ($Action -eq 'Build') { [Castaway.PathGuard]::EngineFingerprint($engine) } else { [Castaway.PathGuard]::RuntimeFingerprint($engine) }
                $valid = $actual -eq $expected
            } catch { $valid = $false }
        }
    }
    if (!$valid) {
        if ($Action -ne 'Build') { throw 'Integridade do ambiente inválida. Prepare o jogo novamente.' }
        [Castaway.PathGuard]::CheckTree($engine)
        $quarantine = Join-Path $cache ('quarantine-' + [Guid]::NewGuid().ToString('N'))
        [IO.Directory]::Move($engine, $quarantine)
        foreach ($name in @('engine-integrity.sha256','runtime-integrity.sha256','live-integrity.sha256')) {
            $old = Join-Path $cache $name
            if (Test-Path -LiteralPath $old) { [IO.File]::Move($old, "$quarantine-$name") }
        }
        Write-Warning "Ambiente anterior preservado em $quarantine. Será feita uma nova preparação."
    }
}
$liveManifest = Join-Path $cache 'live-integrity.sha256'
if (Test-Path -LiteralPath $engine) {
    $liveValid = $false
    if (Test-Path -LiteralPath $liveManifest) {
        $expectedLive = (Get-Content -LiteralPath $liveManifest -Raw).Trim()
        if ($expectedLive -match '\A[0-9A-Fa-f]{64}\z') {
            try { $liveValid = [Castaway.PathGuard]::LiveFingerprint($engine) -eq $expectedLive }
            catch { $liveValid = $false }
        }
    }
    if (!$liveValid) {
        if ($Action -ne 'Build') { throw 'Integridade do ambiente inválida. Prepare o jogo novamente.' }
        # Preserva os dados divergentes sem reutilizar código gerado não verificado.
        [Castaway.PathGuard]::CheckTree($game)
        $quarantineLive = Join-Path $cache ('quarantine-live-' + [Guid]::NewGuid().ToString('N'))
        [Castaway.PathGuard]::EnsureDirectory($quarantineLive)
        foreach ($name in @('vu1-live','ee-live','overlays','entries.txt')) {
            $item = Join-Path $game $name
            $destination = Join-Path $quarantineLive $name
            if ([IO.Directory]::Exists($item)) { [IO.Directory]::Move($item, $destination) }
            elseif ([IO.File]::Exists($item)) { [IO.File]::Move($item, $destination) }
        }
        Write-Warning "Cache anterior preservado em $quarantineLive."
    }
}
if ($Action -ne 'Build') {
    $patchStamp = Join-Path $cache 'runtime-patch.sha256'
    if (!(Test-Path -LiteralPath $patchStamp)) { throw 'Prepare o jogo novamente para aplicar os ajustes do runtime.' }
    [Castaway.PathGuard]::CheckFile($patchStamp)
    if ((Get-Content -LiteralPath $patchStamp -Raw).Trim() -ne (Get-CastawaySha256 (Join-Path $project 'scripts\runtime.py'))) {
        throw 'Os ajustes do runtime mudaram. Prepare o jogo novamente.'
    }
}
if ($Action -ne 'Build') {
    $env:Path = [Environment]::SystemDirectory
}
if ($Action -eq 'Build') {
    $script:compilePercent = -1
    $script:compileStage = 0
    Write-CompileProgress 0
    $env:Path = "$tools\llvm-mingw\bin;$tools\cmake\bin;$tools\ninja;$tools\python;$tools\mingit\cmd;$tools\mingit\usr\bin;$tools\busybox;$env:SystemRoot\System32"
}
if ($Action -eq 'Build') {
    if (Test-Path -LiteralPath $exe) {
        try {
            $probe = [IO.File]::Open($exe, 'Open', 'ReadWrite', 'None')
            $probe.Dispose()
        } catch { throw 'O executável está em uso ou sem acesso de escrita. Feche o jogo e os testes antes de compilar.' }
    }
    $pending = Join-Path $cache 'preparando.lock'
    [IO.File]::WriteAllText($pending, 'Build')
    Write-Host '[setup] Ferramentas…'
    Install-Engine
    Write-CompileProgress 10
    Write-Host "[setup] Compilando com $Jobs tarefas paralelas…"
    $env:Path = "$tools\llvm-mingw\bin;$tools\cmake\bin;$tools\ninja;$tools\python;$tools\mingit\cmd;$tools\mingit\usr\bin;$tools\busybox;$env:SystemRoot\System32"
    $env:PS2_JOBS = "$Jobs"
    Push-Location -LiteralPath $engine
    try {
        Invoke-ProgressCommand "$tools\mingit\usr\bin\bash.exe" @('scripts/setup.sh','--native-only')
        Write-CompileProgress 20
        # Retain entries discovered during play and seed calls through the game's callback table.
        $null = New-Item -ItemType Directory -Force -Path $game
        $entries = Join-Path $game 'entries.txt'
        $targets = @(Get-Content -LiteralPath "$project\config\entries.txt")
        if (Test-Path -LiteralPath $entries) { $targets += @(Get-Content -LiteralPath $entries) }
        $targets | Sort-Object -Unique | Set-Content -LiteralPath $entries -Encoding ASCII
        $discPath = $source.Replace('\','/')
        Invoke-ProgressCommand "$tools\mingit\usr\bin\bash.exe" (@('scripts/port.sh','castaway',$discPath,'--native-only','--frames',"$Frames",'--rounds','3') + $sequence)
    } finally { Pop-Location }
}
if (!(Test-Path -LiteralPath $exe) -or !(Test-Path -LiteralPath $elf)) { throw 'Execute Compilar.cmd primeiro.' }
if ((Get-CastawaySha256 $elf) -ne $profileData.elfSha256) { throw 'O ELF extraído diverge do perfil SLUS_216.64.' }
if ($Action -eq 'Build') {
    Write-CompileProgress 95
    Write-Host "Compilado em $exe"
    if (!(Select-String -LiteralPath "$game\explore.log" -Pattern "stopped after $Frames frames, .*frame limit reached" -Quiet)) {
        Write-Warning 'A última exploração terminou antes do limite. Confira o log e execute Testar.cmd.'
    }
    $fingerprint = [Castaway.PathGuard]::EngineFingerprint($engine)
    [IO.File]::WriteAllText((Join-Path $cache 'engine-integrity.sha256'), $fingerprint)
    [IO.File]::WriteAllText((Join-Path $cache 'runtime-integrity.sha256'), [Castaway.PathGuard]::RuntimeFingerprint($engine))
    [IO.File]::WriteAllText($liveManifest, [Castaway.PathGuard]::LiveFingerprint($engine))
    [IO.File]::WriteAllText((Join-Path $cache 'runtime-patch.sha256'), (Get-CastawaySha256 (Join-Path $project 'scripts\runtime.py')))
    Remove-Item -LiteralPath $pending
    Write-CompileProgress 100
    if (!$prepareOnly) { & "$project\launcher\build.ps1" }
    exit 0
}
$compiler = Join-Path $tools 'llvm-mingw\bin\clang++.exe'
if (!(Test-Path -LiteralPath $compiler)) { throw 'Compilador verificado ausente. Prepare o jogo novamente.' }
$env:PS2_VU_CXX = $compiler
if ($Idioma -ne 'en-US') {
    if ($Transicoes -or $Desempenho) {
        throw 'Os testes com estados de referência usam o idioma original. Use Testar.cmd -Idioma pt-BR para testar desde o início.'
    }
    $languageDir = Join-Path $cache 'idiomas'
    $Idioma = if ($Idioma -eq 'pt-BR') { 'pt-BR' } else { 'pt-PT' }
    & "$tools\python\python.exe" -B -I -X utf8 "$project\scripts\idiomas.py" $source $languageDir $Idioma
    Assert-ExitCode 'Preparação do idioma'
    $env:CASTAWAY_TEXT = Join-Path $languageDir "$Idioma.bin"
}
if ($Action -eq 'Test') {
    if ($Transicoes) {
        & "$tools\python\python.exe" -B -X utf8 -I "$project\tests\transicoes.py" --engine $engine --iso $source
        exit $LASTEXITCODE
    }
    if ($Desempenho) {
        & "$tools\python\python.exe" -B -X utf8 -I "$project\tests\bench.py" --engine $engine --iso $source --repeat $Repeticoes
        exit $LASTEXITCODE
    }
    if ($Ilha) { $sequence = @('--island') }
    & "$tools\python\python.exe" -B -X utf8 -I "$project\tests\boot.py" --engine $engine --iso $source --frames $Frames --every 240 @sequence
    exit $LASTEXITCODE
}
$save = Join-Path $cache 'saves\SLUS-21664'
$windowOptions = @()
if ($Action -eq 'WindowTest') {
    $save = Join-Path $cache ("runs\window-" + [Guid]::NewGuid().ToString('N'))
    $windowOptions = @('--frames',"$Frames")
}
if ($TelaCheia) { $windowOptions += '--fullscreen' }
$env:PS2_WINDOW_TITLE = 'Castaway Recomp | SLUS-21664'
Write-Host "Perfil de vídeo selecionado | $env:CASTAWAY_PROFILE"
if ($env:CASTAWAY_DISC -eq 'ram') {
    Write-Host 'Pré-carregamento da ISO em RAM solicitado (1,05 GiB). A abertura pode levar alguns segundos.'
}
$null = New-Item -ItemType Directory -Path $save -Force
if (!(Test-Path -LiteralPath "$save\castaway.ps2")) {
    & "$tools\python\python.exe" -B -X utf8 -I "$engine\scripts\mcformat.py" "$save\castaway.ps2"
    Assert-ExitCode 'Criação do cartão virtual'
}
Push-Location -LiteralPath $game
try {
    # O executável gráfico pode retornar imediatamente ao PowerShell.
    # Aguarde sua saída antes de selar o cache e liberar o bloqueio.
    $arguments = @("`"$elf`"", '--disc', "`"$source`"", '--window', '--no-record',
        '--game-dir', "`"$game`"", '--memcard', "`"$save\castaway.ps2`"",
        '--quick-dir', "`"$save`"") + $windowOptions
    $start = [Diagnostics.ProcessStartInfo]::new()
    $start.FileName = $exe
    $start.Arguments = $arguments -join ' '
    $start.UseShellExecute = $false
    $process = [Diagnostics.Process]::Start($start)
    try {
        $process.WaitForExit()
        if ($process.ExitCode -ne 0) { throw "Execução falhou (código $($process.ExitCode)). Consulte os logs em $save." }
    } finally { $process.Dispose() }
    [IO.File]::WriteAllText($liveManifest, [Castaway.PathGuard]::LiveFingerprint($engine))
} finally { Pop-Location }
