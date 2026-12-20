# SPDX-License-Identifier: MIT
<#
check_table.ps1 - Mihenk checker for the lean-math domain (Windows PowerShell). READ-ONLY.
Same rules and results as scripts/check_table.py.

For each row of a claims table:
  code row     file + line + needle: is the row still pointing at the same line?
  dataset row  file = decls.csv.gz (Shore): does the record still have the in_cone value written in checked_claim?

Results:
  PASS        the target line has the stored fingerprint (or, without a fingerprint, the needle is on that line)
  MOVED       the stored fingerprint is found on another line: same text, new place (new line number printed)
  CHANGED     the stored fingerprint is found nowhere: the text changed, the check must be redone
  FAIL        no fingerprint and the needle is not on the line, or the Shore record contradicts the table,
              or a located row (a row that names a target file) is incomplete: no line number, neither
              fingerprint nor needle, or a dataset row whose checked_claim names no value
  UNVERIFIED  no location, or the file / dataset is not available (never counted as FAIL)

Fingerprint = "sha256:" + first 16 hex digits of SHA-256 over the UTF-8 text of the target line, trimmed.
For Shore rows: over decl|file|start_line|end_line|in_cone of the record.

Default layout (relative to this script, i.e. the mihenk folder sits next to the clones):
  ..\..\riemann-original            original archive (branch original, 40e56bab)
  ..\..\grh-compact\grh-compact     compact edition (lsernau/grh-lean, folder grh-compact, 72fead10)
  ..\..\mathlib4                    Mathlib (leanprover-community/mathlib4) at 56a00585, the commit pinned by the
                                    compact edition; rows whose target_work names mathlib4. Optional: without it
                                    these rows are UNVERIFIED, never FAIL.
  ..\..\alpoge-statements           L. Alpöge, statements_only.tar.gz (alpo.ge, 7 Dec 2026), unpacked; rows whose
                                    target_work names statements_only.tar.gz (task-008). Optional: without it
                                    these rows are UNVERIFIED, never FAIL.
  ..\..\openai-math                 openai/math at 0a7d702b; rows whose target_work names openai/math (task-012).
                                    Optional: without it these rows are UNVERIFIED, never FAIL.
  ..\..\openai-math-d8a83e95       openai/math at d8a83e95 (14 December 2026); rows whose target_work names
                                    openai/math and whose target_work or target_version names d8a83e95 (task-016).
                                    Optional: without it these rows are UNVERIFIED, never FAIL.
  ..\..\mathlib4-d13f23b7          Mathlib at d13f23b7, the commit pinned by openai/math d8a83e95; rows whose
                                    target_work names mathlib and whose target_work or target_version names d13f23b7
                                    (task-016). Optional: without it these rows are UNVERIFIED, never FAIL.
  ..\..\alpoge-anon-claude         AndrewVSutherland/alpoge-anon-claude at d4095ec (20 December 2026, UTC), the
                                    readable edition of the Alpöge-Anonymous-Claude release; rows whose target_work
                                    names alpoge-anon-claude (task-017, a development map). Optional: without it
                                    these rows are UNVERIFIED, never FAIL.
  ..\..\abc-lean                   lsernau/abc-lean at 6b1a33c1 (18 December 2026); rows whose target_work names
                                    abc-lean. Task-017 has no such row (abc-lean is its source). Optional.
  ..\..\shore\decls.csv.gz          Shore rh-proof-dependencies v0.2.1
Without -Csv, every domains\lean-math\tasks\*\table.csv is checked.

Usage:
  powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\check_table.ps1 [-Csv <table>] [-Original <dir>] [-Compact <dir>] [-Mathlib <dir>] [-Alpoge <dir>] [-OpenAI <dir>] [-OpenAI2 <dir>] [-Mathlib2 <dir>] [-Sutherland <dir>] [-AbcLean <dir>] [-Decls <file>] [-Quiet]
Exit code: 2 if a table is missing; otherwise 1 if a row FAILED or CHANGED; otherwise 3 if a located row is
UNVERIFIED (its target is not available); otherwise 0. MOVED alone gives 0.
#>
param(
  [string[]]$Csv = @(),
  [string]$Original = (Join-Path $PSScriptRoot '..\..\riemann-original'),
  [string]$Compact  = (Join-Path $PSScriptRoot '..\..\grh-compact\grh-compact'),
  [string]$Mathlib  = (Join-Path $PSScriptRoot '..\..\mathlib4'),
  [string]$Alpoge   = (Join-Path $PSScriptRoot '..\..\alpoge-statements'),
  [string]$OpenAI   = (Join-Path $PSScriptRoot '..\..\openai-math'),
  [string]$OpenAI2  = (Join-Path $PSScriptRoot '..\..\openai-math-d8a83e95'),
  [string]$Mathlib2 = (Join-Path $PSScriptRoot '..\..\mathlib4-d13f23b7'),
  [string]$Sutherland = (Join-Path $PSScriptRoot '..\..\alpoge-anon-claude'),
  [string]$AbcLean  = (Join-Path $PSScriptRoot '..\..\abc-lean'),
  [string]$Decls    = (Join-Path $PSScriptRoot '..\..\shore\decls.csv.gz'),
  [switch]$Quiet
)

$ErrorActionPreference = 'Stop'
$utf8 = New-Object System.Text.UTF8Encoding($false)
$sha = [System.Security.Cryptography.SHA256]::Create()
$ORDER = @('PASS', 'MOVED', 'CHANGED', 'FAIL', 'UNVERIFIED')

function Get-Fp([string]$text) {
  $bytes = $utf8.GetBytes($text.Trim())
  $h = $sha.ComputeHash($bytes)
  $hex = -join ($h | ForEach-Object { $_.ToString('x2') })
  return 'sha256:' + $hex.Substring(0, 16)
}
function Get-Col($row, [string[]]$names) {
  foreach ($n in $names) {
    $p = $row.PSObject.Properties[$n]
    if ($null -ne $p -and $null -ne $p.Value -and ([string]$p.Value) -ne '') { return ([string]$p.Value).Trim() }
  }
  return ''
}

if ($Csv.Count -eq 0) {
  $Csv = @(Get-ChildItem -Path (Join-Path $PSScriptRoot '..\domains\lean-math\tasks') -Filter 'table.csv' -Recurse | ForEach-Object { $_.FullName })
}
foreach ($t in $Csv) { if (-not (Test-Path -LiteralPath $t)) { Write-Host "Table not found: $t"; exit 2 } }

Write-Host "original: $Original"
try { $c = & git -C $Original rev-parse --short HEAD 2>$null; if ($c) { Write-Host "          commit $c (expected 40e56bab)" } } catch { }
Write-Host "compact : $Compact"
try { $c = & git -C $Compact rev-parse --short HEAD 2>$null; if ($c) { Write-Host "          commit $c (expected 72fead10)" } } catch { }
Write-Host "mathlib : $Mathlib"
if (Test-Path -LiteralPath $Mathlib) {
  try { $c = & git -C $Mathlib rev-parse --short HEAD 2>$null; if ($c) { Write-Host "          commit $c (expected 56a00585)" } } catch { }
} else { Write-Host "          (not found: Mathlib rows will be UNVERIFIED)" }
Write-Host "openai  : $OpenAI"
Write-Host "openai2 : $OpenAI2"
try { $c = & git -C $OpenAI2 rev-parse --short HEAD 2>$null; if ($c) { Write-Host "          commit $c (expected d8a83e95)" } } catch { }
Write-Host "mathlib2: $Mathlib2"
try { $c = & git -C $Mathlib2 rev-parse --short HEAD 2>$null; if ($c) { Write-Host "          commit $c (expected d13f23b7)" } } catch { }
Write-Host "dataset : $Decls"

$tables = @()
foreach ($t in $Csv) { $tables += ,@($t, @(Import-Csv -LiteralPath $t -Encoding UTF8)) }

# --- Shore records needed by dataset rows ---
# Lean names are case-sensitive (Scale.a and Scale.A are different declarations), so these lookups use ordinal
# (case-sensitive) comparison; a plain PowerShell @{} would mix them up.
$need = New-Object 'System.Collections.Generic.HashSet[string]' ([System.StringComparer]::Ordinal)
$datasetRows = 0
foreach ($tb in $tables) {
  foreach ($r in $tb[1]) {
    if ((Get-Col $r @('file', 'target_file')) -eq 'decls.csv.gz') {
      $datasetRows++
      $n = Get-Col $r @('needle'); if ($n -ne '') { [void]$need.Add($n) }
    }
  }
}
$shoreOk = $false
$found = New-Object 'System.Collections.Generic.Dictionary[string,object]' ([System.StringComparer]::Ordinal)
if ($datasetRows -gt 0 -and (Test-Path -LiteralPath $Decls)) {
  Write-Host "Reading the Shore table (this can take a minute)..."
  $fs = [System.IO.File]::OpenRead($Decls)
  try {
    $gz = New-Object System.IO.Compression.GZipStream($fs, [System.IO.Compression.CompressionMode]::Decompress)
    $sr = New-Object System.IO.StreamReader($gz, $utf8)
    $cols = $sr.ReadLine().Split(',')
    while ($true) {
      $line = $sr.ReadLine()
      if ($null -eq $line) { break }
      if ($line.StartsWith('"')) { $rec = $line | ConvertFrom-Csv -Header $cols; $name = [string]$rec.decl }
      else {
        $k = $line.IndexOf(','); if ($k -lt 0) { continue }
        $name = $line.Substring(0, $k); $rec = $null
      }
      if ($need.Contains($name)) {
        if ($null -eq $rec) { $rec = $line | ConvertFrom-Csv -Header $cols }
        $found[$name] = $rec
      }
    }
    $sr.Close()
  } finally { $fs.Close() }
  $shoreOk = $true
}

$cache = @{}
$grand = @{}; foreach ($k in $ORDER) { $grand[$k] = 0 }
$missFile = 0; $missData = 0
foreach ($tb in $tables) {
  $counts = @{}; foreach ($k in $ORDER) { $counts[$k] = 0 }
  Write-Host ''
  Write-Host ("=== {0} ({1} rows)" -f $tb[0], $tb[1].Count)
  foreach ($r in $tb[1]) {
    $id     = Get-Col $r @('id', 'claim_id')
    $file   = Get-Col $r @('file', 'target_file')
    $lineNo = Get-Col $r @('line', 'target_line')
    $needle = Get-Col $r @('needle')
    $stored = Get-Col $r @('fingerprint')
    $res = 'UNVERIFIED'; $why = ''
    if ($file -eq '') {
      $why = 'no location (' + (Get-Col $r @('category', 'verdict')) + ')'
    }
    elseif ($file -eq 'decls.csv.gz') {
      $m = [regex]::Match((Get-Col $r @('checked_claim')), 'in_cone=(true|false)')
      if (-not $shoreOk) { $why = 'dataset not available'; $missData++ }
      elseif (-not $found.ContainsKey($needle)) { $res = 'FAIL'; $why = 'name not in dataset' }
      elseif (-not $m.Success) { $res = 'FAIL'; $why = 'no in_cone in checked_claim' }
      else {
        $rec = $found[$needle]
        $canon = (@([string]$rec.decl, [string]$rec.file, [string]$rec.start_line, [string]$rec.end_line, [string]$rec.in_cone) -join '|')
        $now = Get-Fp $canon
        if ([string]$rec.in_cone -ne $m.Groups[1].Value) { $res = 'FAIL'; $why = 'Shore in_cone=' + $rec.in_cone + ', table ' + $m.Groups[1].Value }
        elseif ($stored -ne '' -and $stored -ne $now) { $res = 'CHANGED'; $why = 'dataset record changed' }
        else { $res = 'PASS'; $why = 'in_cone=' + $rec.in_cone }
      }
    }
    else {
      $root = $Original
      $work = (Get-Col $r @('target_work')).ToLower()
      $both = $work + ' ' + (Get-Col $r @('target_version')).ToLower()
      if ($work -ne '') {
        if ($work.Contains('statements_only.tar.gz')) { $root = $Alpoge }
        elseif ($work.Contains('alpoge-anon-claude')) { $root = $Sutherland }
        elseif ($work.Contains('abc-lean')) { $root = $AbcLean }
        elseif ($work.Contains('openai/math')) { if ($both.Contains('d8a83e95')) { $root = $OpenAI2 } else { $root = $OpenAI } }
        elseif ($work.Contains('mathlib')) { if ($both.Contains('d13f23b7')) { $root = $Mathlib2 } else { $root = $Mathlib } }
        elseif ($work.Contains('compact')) { $root = $Compact }
      }
      elseif ((Get-Col $r @('edition')).ToLower().StartsWith('compact')) { $root = $Compact }
      $path = Join-Path $root ($file -replace '/', '\')
      $n = 0
      if (-not (Test-Path -LiteralPath $path)) { $why = 'file not found'; $missFile++ }
      elseif ($lineNo -cnotmatch '^[0-9]{1,9}$') { $res = 'FAIL'; $why = 'no line number' }
      else {
        $n = [int]$lineNo
        if (-not $cache.ContainsKey($path)) {
          $lines = [System.IO.File]::ReadAllLines($path, $utf8)
          $hashes = New-Object string[] $lines.Length
          for ($i = 0; $i -lt $lines.Length; $i++) { $hashes[$i] = Get-Fp $lines[$i] }
          $cache[$path] = @($lines, $hashes)
        }
        $lines = $cache[$path][0]; $hashes = $cache[$path][1]
        if ($stored -ne '') {
          if ($n -ge 1 -and $n -le $hashes.Length -and $hashes[$n - 1] -eq $stored) { $res = 'PASS'; $why = "line $n (fingerprint)" }
          else {
            $j = [Array]::IndexOf($hashes, $stored)
            if ($j -ge 0) { $res = 'MOVED'; $why = 'same text now at line ' + ($j + 1) }
            else { $res = 'CHANGED'; $why = "line ${n}: text changed" }
          }
        }
        elseif ($needle -eq '') { $res = 'FAIL'; $why = 'empty needle' }
        elseif ($n -ge 1 -and $n -le $lines.Length -and $lines[$n - 1].Trim().Contains($needle)) { $res = 'PASS'; $why = "line $n (needle)" }
        else { $res = 'FAIL'; $why = "line ${n}: needle not found" }
      }
    }
    $counts[$res]++
    if ((-not $Quiet) -or $res -ne 'PASS') {
      $color = 'Yellow'
      if ($res -eq 'PASS') { $color = 'Green' } elseif ($res -eq 'FAIL' -or $res -eq 'CHANGED') { $color = 'Red' } elseif ($res -eq 'MOVED') { $color = 'Cyan' }
      Write-Host ('{0,-11} {1,-34} {2}' -f $res, $id, $why) -ForegroundColor $color
    }
  }
  Write-Host ('--- ' + (($ORDER | ForEach-Object { "$_ " + $counts[$_] }) -join ', '))
  foreach ($k in $ORDER) { $grand[$k] += $counts[$k] }
}
Write-Host ''
Write-Host ('=== TOTAL: ' + (($ORDER | ForEach-Object { "$_ " + $grand[$_] }) -join ', '))
$miss = $missFile + $missData
if ($miss -gt 0) {
  Write-Host ("NO VERDICT: located rows not checked: $miss (file not found $missFile, dataset not available $missData). " +
              'A target is not available; check that each target is present at the version named in the task README.')
}
if ($grand['FAIL'] -gt 0 -or $grand['CHANGED'] -gt 0) { exit 1 }
if ($miss -gt 0) { exit 3 }
exit 0
