# Fallout 1 PT-BR: instalador e desinstalador (Windows). Chamado por INSTALAR.bat / DESINSTALAR.bat.
# Uso: powershell -ExecutionPolicy Bypass -File instalar.ps1 [-Desinstalar] [-Jogo "<pasta do jogo>"] [-SemPausa]
param([switch]$Desinstalar, [string]$Jogo = '', [switch]$SemPausa)
$ErrorActionPreference = 'Stop'
$Pacote = Split-Path -Parent $MyInvocation.MyCommand.Path
$Lista = 'ptbr-instalados.txt'
$Backup = 'backup-ptbr'

function Fim($msg, $cod) {
    Write-Host ''
    Write-Host $msg
    if (-not $SemPausa) { Read-Host 'Aperte Enter para fechar' | Out-Null }
    exit $cod
}

function EhJogo($p) {
    if (-not $p -or -not (Test-Path -LiteralPath $p)) { return $false }
    if (-not (Test-Path -LiteralPath (Join-Path $p 'MASTER.DAT'))) { return $false }
    foreach ($exe in 'falloutw.exe', 'fallout.exe', 'falloutwHR.exe', 'fallout-ce.exe') {
        if (Test-Path -LiteralPath (Join-Path $p $exe)) { return $true }
    }
    return $false
}

function Candidatos {
    $c = New-Object System.Collections.Generic.List[string]
    $c.Add((Split-Path -Parent $Pacote)); $c.Add($Pacote); $c.Add((Get-Location).Path)
    # Steam: pasta principal + bibliotecas do libraryfolders.vdf
    $steams = @()
    foreach ($k in 'HKCU:\Software\Valve\Steam', 'HKLM:\SOFTWARE\WOW6432Node\Valve\Steam', 'HKLM:\SOFTWARE\Valve\Steam') {
        try { $v = Get-ItemProperty -Path $k -ErrorAction Stop; if ($v.SteamPath) { $steams += $v.SteamPath }; if ($v.InstallPath) { $steams += $v.InstallPath } } catch {}
    }
    $steams += "${env:ProgramFiles(x86)}\Steam", "$env:ProgramFiles\Steam"
    foreach ($s in ($steams | Select-Object -Unique)) {
        $c.Add((Join-Path $s 'steamapps\common\Fallout'))
        $vdf = Join-Path $s 'steamapps\libraryfolders.vdf'
        if (Test-Path -LiteralPath $vdf) {
            foreach ($m in [regex]::Matches((Get-Content -LiteralPath $vdf -Raw), '"path"\s+"([^"]+)"')) {
                $c.Add((Join-Path ($m.Groups[1].Value -replace '\\\\', '\') 'steamapps\common\Fallout'))
            }
        }
    }
    # GOG
    foreach ($k in 'HKLM:\SOFTWARE\WOW6432Node\GOG.com\Games\*', 'HKLM:\SOFTWARE\GOG.com\Games\*') {
        try { Get-ItemProperty -Path $k -ErrorAction Stop | Where-Object { $_.gameName -like 'Fallout*' -and $_.gameName -notmatch '2|3|4|76|Tactics|New Vegas' } | ForEach-Object { $c.Add($_.path) } } catch {}
    }
    foreach ($d in 'C:\GOG Games\Fallout', "${env:ProgramFiles(x86)}\GOG Galaxy\Games\Fallout", "$env:ProgramFiles\GOG Galaxy\Games\Fallout",
                   "${env:ProgramFiles(x86)}\GOG.com\Fallout") { $c.Add($d) }
    return $c
}

function AcharJogo {
    if ($Jogo) { if (EhJogo $Jogo) { return (Resolve-Path -LiteralPath $Jogo).Path }; Fim "A pasta informada nao parece ser do Fallout 1 (falta MASTER.DAT ou o .exe): $Jogo" 2 }
    $vistos = @{}   # no Windows a caixa nao importa: "steam" e "Steam" sao a mesma pasta
    $achados = @(Candidatos | Where-Object { EhJogo $_ } | ForEach-Object { (Resolve-Path -LiteralPath $_).Path.TrimEnd('\') } |
                 Where-Object { $k = $_.ToLower(); if ($vistos.ContainsKey($k)) { $false } else { $vistos[$k] = 1; $true } })
    if ($achados.Count -eq 1) { return $achados[0] }
    if ($achados.Count -gt 1) {
        Write-Host 'Achei mais de uma instalacao do Fallout 1:'
        for ($i = 0; $i -lt $achados.Count; $i++) { Write-Host "  [$($i + 1)] $($achados[$i])" }
        $r = Read-Host 'Digite o numero da que quer usar'
        if ($r -match '^\d+$' -and [int]$r -ge 1 -and [int]$r -le $achados.Count) { return $achados[[int]$r - 1] }
        Fim 'Escolha invalida. Nada foi alterado.' 2
    }
    Write-Host 'Nao achei o Fallout 1 sozinho.'
    $p = (Read-Host 'Cole aqui o caminho da pasta do jogo (a que tem MASTER.DAT)').Trim('"', ' ')
    if (EhJogo $p) { return (Resolve-Path -LiteralPath $p).Path }
    Fim 'Essa pasta nao parece ser do Fallout 1. Nada foi alterado.' 2
}

function TrocarIdioma($cfg, $idioma) {
    $b = [IO.File]::ReadAllBytes($cfg); $t = [Text.Encoding]::GetEncoding(1252).GetString($b)
    $nl = if ($t.Contains("`r`n")) { "`r`n" } else { "`n" }
    if ($t -match '(?im)^language=.*$') { $t = [regex]::Replace($t, '(?im)^language=[^\r\n]*', "language=$idioma") }
    elseif ($t -match '(?im)^\[system\]') { $t = [regex]::Replace($t, '(?im)^\[system\][^\r\n]*', "`$0${nl}language=$idioma") }
    else { $t = $t + "${nl}[system]${nl}language=$idioma${nl}" }
    [IO.File]::WriteAllBytes($cfg, [Text.Encoding]::GetEncoding(1252).GetBytes($t))
}

Write-Host '=== Fallout 1 PT-BR: traducao e dublagem ==='
$jogo = AcharJogo
Write-Host "Jogo: $jogo"
$lista = Join-Path $jogo $Lista
$bak = Join-Path $jogo $Backup

if ($Desinstalar) {
    if (-not (Test-Path -LiteralPath $lista)) { Fim 'A traducao nao esta instalada nesta pasta (nao achei ptbr-instalados.txt).' 1 }
    $rels = Get-Content -LiteralPath $lista -Encoding UTF8 | Where-Object { $_ }
    foreach ($r in $rels) { $f = Join-Path $jogo $r; if (Test-Path -LiteralPath $f) { Remove-Item -LiteralPath $f -Force } }
    if (Test-Path -LiteralPath $bak) {
        Get-ChildItem -LiteralPath $bak -Recurse -File | ForEach-Object {
            $rel = $_.FullName.Substring($bak.Length + 1); $dest = Join-Path $jogo $rel
            New-Item -ItemType Directory -Force -Path (Split-Path -Parent $dest) | Out-Null
            Copy-Item -LiteralPath $_.FullName -Destination $dest -Force
        }
        Remove-Item -LiteralPath $bak -Recurse -Force
    }
    # apaga pastas que ficaram vazias (so as criadas pela traducao)
    $dirs = $rels | ForEach-Object { Split-Path -Parent (Join-Path $jogo $_) } | Select-Object -Unique | Sort-Object { $_.Length } -Descending
    foreach ($d in $dirs) { while ($d -and $d.Length -gt $jogo.Length -and (Test-Path -LiteralPath $d) -and -not (Get-ChildItem -LiteralPath $d -Force)) { Remove-Item -LiteralPath $d -Force; $d = Split-Path -Parent $d } }
    Remove-Item -LiteralPath $lista -Force
    Fim 'Desinstalado. O jogo voltou ao estado de antes (fallout.cfg e arquivos originais restaurados).' 0
}

$dados = Join-Path $Pacote 'DATA'
if (-not (Test-Path -LiteralPath $dados)) { Fim 'Nao achei a pasta DATA ao lado deste instalador. Descompacte o ZIP inteiro e rode de novo.' 1 }
$jaInstalados = @{}
if (Test-Path -LiteralPath $lista) { Get-Content -LiteralPath $lista -Encoding UTF8 | ForEach-Object { if ($_) { $jaInstalados[$_.ToLower()] = 1 } } }

# 1) backup do fallout.cfg e de qualquer arquivo do jogo que sera substituido (so na primeira vez)
New-Item -ItemType Directory -Force -Path $bak | Out-Null
$cfg = Join-Path $jogo 'fallout.cfg'
if ((Test-Path -LiteralPath $cfg) -and -not (Test-Path -LiteralPath (Join-Path $bak 'fallout.cfg'))) { Copy-Item -LiteralPath $cfg -Destination (Join-Path $bak 'fallout.cfg') }
$arquivos = Get-ChildItem -LiteralPath $dados -Recurse -File
$rels = New-Object System.Collections.Generic.List[string]
$n = 0; $salvos = 0
foreach ($f in $arquivos) {
    $rel = 'DATA\' + $f.FullName.Substring($dados.Length + 1)
    $dest = Join-Path $jogo $rel
    if ((Test-Path -LiteralPath $dest) -and -not $jaInstalados.ContainsKey($rel.ToLower())) {
        $b = Join-Path $bak $rel
        if (-not (Test-Path -LiteralPath $b)) { New-Item -ItemType Directory -Force -Path (Split-Path -Parent $b) | Out-Null; Copy-Item -LiteralPath $dest -Destination $b; $salvos++ }
    }
    New-Item -ItemType Directory -Force -Path (Split-Path -Parent $dest) | Out-Null
    Copy-Item -LiteralPath $f.FullName -Destination $dest -Force
    $rels.Add($rel); $n++
    if ($n % 500 -eq 0) { Write-Host "  $n de $($arquivos.Count) arquivos..." }
}
[IO.File]::WriteAllLines($lista, $rels, (New-Object Text.UTF8Encoding($false)))
# 2) idioma
if (Test-Path -LiteralPath $cfg) { TrocarIdioma $cfg 'portuguese' } else { Write-Host 'Aviso: fallout.cfg nao existe; abra o jogo uma vez e rode o instalador de novo.' }
Fim "Instalado! $n arquivos copiados ($salvos originais guardados em $Backup). Abra o jogo normalmente.`nPara voltar ao original, rode DESINSTALAR.bat." 0
