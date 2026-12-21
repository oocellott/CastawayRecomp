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
Remove-Item Env:\CASTAWAY_TEXT -ErrorAction SilentlyContinue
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
$profileData = Get-Content -LiteralPath (Join-Path $project 'config\SLUS-21664.json') -Raw | ConvertFrom-Json
if (!$WorkDir) {
    $sibling = [IO.Path]::GetFullPath((Join-Path $project '..\..\work'))
    if ((Split-Path (Split-Path $project) -Leaf) -eq 'outputs' -and (Test-Path "$sibling\castaway.local.json")) {
        $WorkDir = $sibling
    } else {
        $WorkDir = Join-Path $project 'local'
    }
}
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
    if ($Action -eq 'Build') {
        $buildLock = [IO.File]::Open($lockFile,'OpenOrCreate','ReadWrite','None')
    } else {
        $buildLock = [IO.File]::Open($lockFile,'OpenOrCreate','Read','Read')
    }
} catch { throw "Conflito de compilação ou acesso negado em $lockFile. $($_.Exception.Message)" }
$sequence = @('--press','1080:start:15','--press','1380:cross:8','--press','1740:cross:8','--press','2040:cross:8')

function Assert-ExitCode([string]$Step) {
    if ($Step -eq 'Execução' -and $LASTEXITCODE -eq 3) {
        throw "O jogo parou inesperadamente. Consulte o fim do log em $save\logs. Para testar o perfil anterior, use Jogar.cmd -Video Original."
    }
    if ($LASTEXITCODE -ne 0) { throw "$Step falhou (código $LASTEXITCODE)." }
}
function Install-Engine {
    $revision = $profileData.upstream
    $zip = Join-Path $cache 'pinned.zip'
    if (!(Test-Path -LiteralPath $zip)) {
        & curl.exe -fLsS --retry 2 "https://codeload.github.com/exoteric33/ps2-native-recomp/zip/$revision" -o "$zip.part"
        Assert-ExitCode 'Download do recompilador'
        if ((Get-CastawaySha256 "$zip.part") -ne $profileData.archiveSha256) { throw 'Download do recompilador incompleto.' }
        Move-Item -LiteralPath "$zip.part" -Destination $zip
    }
    if ((Get-CastawaySha256 $zip) -ne $profileData.archiveSha256) {
        throw 'O pacote do recompilador diverge do SHA-256 registrado. Confira a origem do ZIP.'
    }
    if (!(Test-Path -LiteralPath $engine)) {
        $null = New-Item -ItemType Directory -Path $engine
        & tar.exe -xf $zip --strip-components 1 -C $engine
        Assert-ExitCode 'Extração do recompilador'
    }
    if (!(Test-Path -LiteralPath "$engine\scripts\port.sh")) { throw 'Pasta do recompilador incompleta.' }
    & powershell.exe -NoProfile -ExecutionPolicy Bypass -File "$engine\scripts\portable.ps1"
    Assert-ExitCode 'Configuração do compilador'
    & "$tools\python\python.exe" -X utf8 -I "$project\scripts\runtime.py" $engine
    Assert-ExitCode 'Ajustes do runtime'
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
    Write-Host '[setup] Compilando…'
    $env:Path = "$tools\llvm-mingw\bin;$tools\cmake\bin;$tools\ninja;$tools\python;$tools\mingit\cmd;$tools\mingit\usr\bin;$tools\busybox;$env:SystemRoot\System32"
    $env:PS2_JOBS = "$Jobs"
    Push-Location -LiteralPath $engine
    try {
        & "$tools\mingit\usr\bin\bash.exe" scripts/setup.sh --native-only
        Assert-ExitCode 'Preparação do runtime'
        # Retain entries discovered during play and seed calls through the game's callback table.
        $null = New-Item -ItemType Directory -Force -Path $game
        $entries = Join-Path $game 'entries.txt'
        $targets = @(Get-Content -LiteralPath "$project\config\entries.txt")
        if (Test-Path -LiteralPath $entries) { $targets += @(Get-Content -LiteralPath $entries) }
        $targets | Sort-Object -Unique | Set-Content -LiteralPath $entries -Encoding ASCII
        $discPath = $source.Replace('\','/')
        & "$tools\mingit\usr\bin\bash.exe" scripts/port.sh castaway $discPath --native-only --frames $Frames --rounds 3 @sequence
        Assert-ExitCode 'Recompilação'
    } finally { Pop-Location }
}
if (!(Test-Path -LiteralPath $exe) -or !(Test-Path -LiteralPath $elf)) { throw 'Execute Compilar.cmd primeiro.' }
if ((Get-CastawaySha256 $elf) -ne $profileData.elfSha256) { throw 'O ELF extraído diverge do perfil SLUS_216.64.' }
if ($Action -eq 'Build') {
    Write-Host "Compilado em $exe"
    if (!(Select-String -LiteralPath "$game\explore.log" -Pattern "stopped after $Frames frames, .*frame limit reached" -Quiet)) {
        Write-Warning 'A última exploração terminou antes do limite. Confira o log e execute Testar.cmd.'
    }
    Remove-Item -LiteralPath $pending
    if (!$prepareOnly) { & "$project\launcher\build.ps1" }
    exit 0
}
if ($Idioma -ne 'en-US') {
    if ($Transicoes -or $Desempenho) {
        throw 'Os testes com estados de referência usam o idioma original. Use Testar.cmd -Idioma pt-BR para testar desde o início.'
    }
    $languageDir = Join-Path $cache 'idiomas'
    $Idioma = if ($Idioma -eq 'pt-BR') { 'pt-BR' } else { 'pt-PT' }
    & "$tools\python\python.exe" -I -X utf8 "$project\scripts\idiomas.py" $source $languageDir $Idioma
    Assert-ExitCode 'Preparação do idioma'
    $env:CASTAWAY_TEXT = Join-Path $languageDir "$Idioma.bin"
}
if ($Action -eq 'Test') {
    if ($Transicoes) {
        & "$tools\python\python.exe" -X utf8 -I "$project\tests\transicoes.py" --engine $engine --iso $source
        exit $LASTEXITCODE
    }
    if ($Desempenho) {
        & "$tools\python\python.exe" -X utf8 -I "$project\tests\bench.py" --engine $engine --iso $source --repeat $Repeticoes
        exit $LASTEXITCODE
    }
    if ($Ilha) { $sequence = @('--island') }
    & "$tools\python\python.exe" -X utf8 -I "$project\tests\boot.py" --engine $engine --iso $source --frames $Frames --every 240 @sequence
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
    & "$tools\python\python.exe" -X utf8 -I "$engine\scripts\mcformat.py" "$save\castaway.ps2"
    Assert-ExitCode 'Criação do cartão virtual'
}
Push-Location -LiteralPath $game
try {
    & $exe $elf --disc $source --window --no-record --game-dir $game --memcard "$save\castaway.ps2" --quick-dir $save @windowOptions
    Assert-ExitCode 'Execução'
} finally { Pop-Location }
