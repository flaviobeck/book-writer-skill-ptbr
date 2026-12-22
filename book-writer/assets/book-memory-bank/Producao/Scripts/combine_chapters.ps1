# Combine chapter files into Manuscrito\LIVRO_COMPILADO.md.
#
# Reading order: Prologue, Chapter 1..N (InterludeN follows ChapterN), Epilogue.
# Names may use spaces, underscores, or hyphens: Capitulo01.md, capitulo-1.md,
# "Capitulo 1 - A Estrada.md". Old copies such as Capitulo01_antigo.md are skipped.
#
# Usage: combine_chapters.ps1 [-Strict]
#   -Strict  Stop if any chapter still contains a [PESQUISA NECESSARIA] flag.
#
# Exit codes: 0 success, 1 assembly error, 3 open research flags.
# The previous LIVRO_COMPILADO.md is only replaced after a complete, successful build.

param([switch]$Strict)

if ([Console]::IsOutputRedirected -or [Console]::IsErrorRedirected) {
    [Console]::OutputEncoding = New-Object System.Text.UTF8Encoding($false)
}
$ErrorActionPreference = 'Stop'

$projectRoot = (Get-Item $PSScriptRoot).Parent.Parent.Parent.FullName
$chaptersDir = Join-Path $projectRoot 'Capitulos'
$manuscriptDir = Join-Path $projectRoot 'Manuscrito'
$outputFile = Join-Path $manuscriptDir 'LIVRO_COMPILADO.md'
$frontMatterFile = Join-Path $projectRoot 'Elementos_Iniciais.md'
$backMatterFile = Join-Path $projectRoot 'Elementos_Finais.md'
$pageBreak = "<div style='page-break-before: always;'></div>"
$flag = '[PESQUISA NECESSARIA'
$utf8 = New-Object System.Text.UTF8Encoding($false)

function Write-BookWarning([string]$Message) {
    [Console]::Error.WriteLine("Aviso: $Message")
}

function Stop-Build([string]$Message, [int]$Code = 1) {
    [Console]::Error.WriteLine("Erro: $Message")
    exit $Code
}

# Returns section/number/order for a recognized name, 'retired' for an old
# copy, and $null for a file that is not part of the book.
function Get-ChapterKey([string]$Stem) {
    $name = $Stem.ToLowerInvariant()
    if ($name -match '^pr(?:o|ó)logo(.*)$') {
        $section = 0; $number = 0; $order = 0; $rest = $Matches[1]
    } elseif ($name -match '^cap(?:i|í)tulo[\s_.-]*(\d+)(.*)$') {
        $section = 1; $number = [int]$Matches[1]; $order = 0; $rest = $Matches[2]
    } elseif ($name -match '^interl(?:u|ú)dio[\s_.-]*(\d+)(.*)$') {
        $section = 1; $number = [int]$Matches[1]; $order = 1; $rest = $Matches[2]
    } elseif ($name -match '^ep(?:i|í)logo(.*)$') {
        $section = 2; $number = 0; $order = 0; $rest = $Matches[1]
    } else {
        return $null
    }

    $rest = ($rest -replace '[()]', ' ') -replace '^[\s_.-]+', '' -replace '[\s_.-]+$', ''
    if ($rest -match '^(antigo|rascunho|backup|copia|copy|bak|draft|old|reserva|arquivo|anterior|prev|previous|archive|wip|v\d+|rev\d*)([\s_.-]*\d+)?$') {
        return 'retired'
    }
    return [pscustomobject]@{ Section = $section; Number = $number; Order = $order }
}

# Puts blank lines around "---" so Pandoc reads a scene break, not a heading.
function Format-SceneBreaks([string]$Text) {
    $lines = @($Text -split "`r?`n")
    if ($lines.Count -gt 0 -and $lines[-1] -eq '') {
        if ($lines.Count -gt 1) { $lines = @($lines[0..($lines.Count - 2)]) } else { $lines = @() }
    }
    $out = New-Object System.Collections.Generic.List[string]
    $fenceChar = ''
    $fenceLength = 0
    $inYaml = $false
    $needBlank = $false
    $previous = ''

    for ($i = 0; $i -lt $lines.Count; $i++) {
        $line = $lines[$i]
        if ($i -eq 0 -and $line -match '^ *--- *$' -and $lines.Count -gt 1 -and $lines[1] -match '^[A-Za-z0-9_-]+:') {
            $out.Add('---'); $inYaml = $true; continue
        }
        if ($inYaml) {
            $out.Add($line)
            if ($line -match '^(---|\.\.\.) *$') { $inYaml = $false; $previous = $line }
            continue
        }
        $isFenceLine = $false
        if ($line -match '^ {0,3}(`{3,}|~{3,})(.*)$') {
            $marker = $Matches[1]
            $rest = $Matches[2]
            if ($fenceLength -eq 0) {
                $fenceChar = $marker.Substring(0, 1)
                $fenceLength = $marker.Length
                $isFenceLine = $true
            } elseif ($marker.Substring(0, 1) -eq $fenceChar -and $marker.Length -ge $fenceLength -and $rest -match '^\s*$') {
                $fenceLength = 0
                $isFenceLine = $true
            }
        }
        if (-not $isFenceLine -and $fenceLength -eq 0 -and $line -match '^ *--- *$') {
            if ($previous -ne '') { $out.Add('') }
            $out.Add('---')
            $previous = '---'
            $needBlank = $true
            continue
        }
        if ($needBlank -and $line -ne '') { $out.Add('') }
        $needBlank = $false
        $out.Add($line)
        $previous = $line
    }
    return ($out -join "`n") + "`n"
}

if (-not (Test-Path -LiteralPath $chaptersDir -PathType Container)) {
    Stop-Build "Pasta de capítulos não encontrada em $chaptersDir"
}
New-Item -ItemType Directory -Force -Path $manuscriptDir | Out-Null

$entries = @()
foreach ($file in Get-ChildItem -LiteralPath $chaptersDir -File | Where-Object { $_.Extension -eq '.md' }) {
    $key = Get-ChapterKey $file.BaseName
    if ($null -eq $key) {
        Write-BookWarning "Ignorando $($file.Name) (o nome não corresponde a prólogo, capítulo, interlúdio ou epílogo)"
    } elseif ($key -is [string]) {
        Write-BookWarning "Ignorando $($file.Name) (parece uma cópia antiga)"
    } else {
        $entries += [pscustomobject]@{ Section = $key.Section; Number = $key.Number; Order = $key.Order; File = $file }
    }
}

if ($entries.Count -eq 0) { Stop-Build "Nenhum capítulo encontrado em $chaptersDir" }

$entries = @($entries | Sort-Object Section, Number, Order)

$duplicates = @($entries | Group-Object Section, Number, Order | Where-Object { $_.Count -gt 1 })
if ($duplicates.Count -gt 0) {
    foreach ($group in $duplicates) {
        [Console]::Error.WriteLine('Erro: estes arquivos ocupam a mesma posição no livro:')
        foreach ($entry in $group.Group) { [Console]::Error.WriteLine("  $($entry.File.FullName)") }
    }
    exit 1
}

$numbers = @($entries | Where-Object { $_.Section -eq 1 -and $_.Order -eq 0 } | ForEach-Object { $_.Number })
$gaps = @()
for ($i = 1; $i -lt $numbers.Count; $i++) {
    if ($numbers[$i] -gt $numbers[$i - 1] + 1) { $gaps += "$($numbers[$i - 1] + 1)-$($numbers[$i] - 1)" }
}
if ($gaps.Count -gt 0) { Write-BookWarning "Números de capítulo ausentes: $($gaps -join ' ')" }

$sources = @()
if (Test-Path -LiteralPath $frontMatterFile) { $sources += $frontMatterFile }
$sources += @($entries | ForEach-Object { $_.File.FullName })
if (Test-Path -LiteralPath $backMatterFile) { $sources += $backMatterFile }

$tempOutput = Join-Path $manuscriptDir ('.combined.' + [guid]::NewGuid().ToString('N'))
try {
    $texts = @{}
    $flagged = 0
    foreach ($source in $sources) {
        try {
            $texts[$source] = [IO.File]::ReadAllText($source, $utf8)
        } catch {
            Stop-Build "Não foi possível ler $source"
        }
        $count = ([regex]::Matches($texts[$source], [regex]::Escape($flag))).Count
        if ($count -gt 0) {
            Write-BookWarning "$(Split-Path -Leaf $source) tem $count marcador(es) [PESQUISA NECESSARIA] aberto(s)"
            $flagged += $count
        }
    }
    if ($Strict -and $flagged -gt 0) {
        Stop-Build "Resolva $flagged marcador(es) de pesquisa antes da compilação final." 3
    }

    Write-Host "Compilando $($entries.Count) arquivo(s) de capítulo..."
    $builder = New-Object System.Text.StringBuilder
    foreach ($source in $sources) {
        if ([string]::IsNullOrWhiteSpace($texts[$source])) {
            Write-BookWarning "Ignorando $(Split-Path -Leaf $source) (o arquivo está vazio)"
            continue
        }
        if ($builder.Length -gt 0) { [void]$builder.Append("`n`n$pageBreak`n`n") }
        [void]$builder.Append((Format-SceneBreaks $texts[$source]))
    }
    if ($builder.Length -eq 0) {
        Stop-Build 'Todos os capítulos estão vazios. O manuscrito anterior foi preservado.'
    }

    [IO.File]::WriteAllText($tempOutput, $builder.ToString(), $utf8)
    Move-Item -LiteralPath $tempOutput -Destination $outputFile -Force

    $plain = $builder.ToString().Replace($pageBreak, ' ')
    $words = ([regex]::Matches($plain, '\S+')).Count
    Write-Host "Manuscrito concluído: $outputFile"
    Write-Host "Arquivos de capítulo: $($entries.Count). Palavras estimadas: $words."
} catch {
    [Console]::Error.WriteLine("Erro: falha ao compilar o manuscrito: $_")
    exit 1
} finally {
    if (Test-Path -LiteralPath $tempOutput) { Remove-Item -LiteralPath $tempOutput -Force }
}
