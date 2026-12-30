param(
    [string]$Pet = 'all',
    [string]$CodexHome = $(if ($env:CODEX_HOME) { $env:CODEX_HOME } else { Join-Path $HOME '.codex' })
)
$ErrorActionPreference = 'Stop'

$petsSourceRoot = Join-Path $PSScriptRoot 'pets'
if (-not (Test-Path -LiteralPath $petsSourceRoot -PathType Container)) {
    throw "Pets directory not found: $petsSourceRoot"
}

$available = Get-ChildItem -LiteralPath $petsSourceRoot -Directory | Sort-Object Name
if (-not $available) {
    throw "No pet packages found under: $petsSourceRoot"
}

# Friendly aliases -> canonical directory/id names
$aliases = @{
    'all'                   = 'all'
    'chatgptdragongirl'     = 'chatgpt-dragon-girl'
    'chatgpt-dragon-girl'   = 'chatgpt-dragon-girl'
    'normal'                = 'chatgpt-dragon-girl'
    'gpt-pet'               = 'chatgpt-dragon-girl'
    'nerfedgptdragongirl'   = 'nerfed-gpt-dragon-girl'
    'nerfed-gpt-dragon-girl'= 'nerfed-gpt-dragon-girl'
    'nerfed'                = 'nerfed-gpt-dragon-girl'
}

$normalized = $Pet.Trim().ToLowerInvariant()
if ($aliases.ContainsKey($normalized)) {
    $normalized = $aliases[$normalized]
}

if ($normalized -eq 'all') {
    $targets = @($available)
} else {
    $targets = @($available | Where-Object { $_.Name.ToLowerInvariant() -eq $normalized })
    if (-not $targets) {
        $names = ($available | ForEach-Object { $_.Name }) -join ', '
        throw "Unknown pet '$Pet'. Available options: all, $names"
    }
}

if ([string]::IsNullOrWhiteSpace($CodexHome)) {
    throw 'CodexHome must not be empty.'
}
$CodexHome = [IO.Path]::GetFullPath($CodexHome)
$petsRoot = Join-Path $CodexHome 'pets'
$backupRoot = Join-Path $CodexHome 'pet-backups'

# Validate all selected pet packages before writing anything.
$validated = @()
foreach ($dir in $targets) {
    if ($dir.Attributes -band [IO.FileAttributes]::ReparsePoint) {
        throw "Source pet directory must not be a symbolic link/junction: $($dir.FullName)"
    }
    $manifestPath = Join-Path $dir.FullName 'pet.json'
    $sheetPath = Join-Path $dir.FullName 'spritesheet.webp'
    if (-not (Test-Path -LiteralPath $manifestPath -PathType Leaf) -or
        -not (Test-Path -LiteralPath $sheetPath -PathType Leaf)) {
        throw "Missing pet.json or spritesheet.webp in $($dir.Name)."
    }
    foreach ($srcFile in @($manifestPath, $sheetPath)) {
        if ((Get-Item -LiteralPath $srcFile -Force).Attributes -band [IO.FileAttributes]::ReparsePoint) {
            throw "Source file must not be a symbolic link: $srcFile"
        }
    }
    $manifest = Get-Content -LiteralPath $manifestPath -Raw -Encoding UTF8 | ConvertFrom-Json
    if ([string]::IsNullOrWhiteSpace($manifest.id) -or $manifest.id -cnotmatch '^[a-z0-9][a-z0-9-]{1,62}$') {
        throw "Invalid pet id in $($dir.Name)/pet.json."
    }
    if ($manifest.id -cne $dir.Name) {
        throw "Pet id '$($manifest.id)' does not match folder name '$($dir.Name)'."
    }
    if ($manifest.spriteVersionNumber -ne 2 -or $manifest.spritesheetPath -cne 'spritesheet.webp') {
        throw "Invalid v2 pet manifest in $($dir.Name)/pet.json. Expected spriteVersionNumber=2 and spritesheetPath=spritesheet.webp."
    }
    $sheet = [IO.File]::ReadAllBytes($sheetPath)
    if ($sheet.Length -lt 25 -or
        [Text.Encoding]::ASCII.GetString($sheet, 0, 4) -ne 'RIFF' -or
        [Text.Encoding]::ASCII.GetString($sheet, 8, 4) -ne 'WEBP' -or
        [Text.Encoding]::ASCII.GetString($sheet, 12, 4) -ne 'VP8L' -or
        $sheet[20] -ne 0x2f) {
        throw "Expected a static lossless VP8L WebP spritesheet in $($dir.Name)."
    }
    $riffLen = [BitConverter]::ToUInt32($sheet, 4)
    if (($riffLen + 8) -ne $sheet.Length) {
        throw "Invalid WebP RIFF container length in $($dir.Name)."
    }
    $bits = [BitConverter]::ToUInt32($sheet, 21)
    if ((1 + ($bits -band 0x3fff)) -ne 1536 -or (1 + (($bits -shr 14) -band 0x3fff)) -ne 2288) {
        throw "Expected a 1536 x 2288 spritesheet in $($dir.Name)."
    }
    $validated += [PSCustomObject]@{
        Id           = $manifest.id
        DisplayName  = $manifest.displayName
        SourceDir    = $dir.FullName
        Destination  = Join-Path $petsRoot $manifest.id
    }
}

# Do not follow existing links/junctions when writing or backing up files.
$checkDirs = @($CodexHome, $petsRoot, $backupRoot) + ($validated | ForEach-Object { $_.Destination })
foreach ($path in $checkDirs) {
    if (Test-Path -LiteralPath $path) {
        $item = Get-Item -LiteralPath $path -Force
        if (-not $item.PSIsContainer -or ($item.Attributes -band [IO.FileAttributes]::ReparsePoint)) {
            throw "An installation directory is a file or a symbolic link/junction: $path"
        }
    }
}

foreach ($entry in $validated) {
    $destination = $entry.Destination
    if (Test-Path -LiteralPath $destination) {
        $linkedItems = Get-ChildItem -LiteralPath $destination -Recurse -Force | Where-Object {
            $_.Attributes -band [IO.FileAttributes]::ReparsePoint
        }
        if ($linkedItems) {
            throw "The existing pet '$($entry.Id)' contains symbolic links/junctions."
        }
        New-Item -ItemType Directory -Path $backupRoot -Force | Out-Null
        $backupName = '{0}-{1}-{2}' -f $entry.Id, (Get-Date -Format 'yyyyMMdd-HHmmss'), ([Guid]::NewGuid().ToString('N'))
        $backup = Join-Path $backupRoot $backupName
        Copy-Item -LiteralPath $destination -Destination $backup -Recurse -Force
        Write-Host "Backed up previous '$($entry.Id)' to: $backup"
    }

    New-Item -ItemType Directory -Path $destination -Force | Out-Null
    foreach ($name in @('pet.json', 'spritesheet.webp')) {
        $sourcePath = Join-Path $entry.SourceDir $name
        $targetPath = Join-Path $destination $name
        Copy-Item -LiteralPath $sourcePath -Destination $targetPath -Force
        if ((Get-FileHash -LiteralPath $sourcePath -Algorithm SHA256).Hash -ne
            (Get-FileHash -LiteralPath $targetPath -Algorithm SHA256).Hash) {
            throw "Copy verification failed for $($entry.Id)/$name. Restore your previous pet from pet-backups if needed."
        }
    }
    Write-Host "Installed '$($entry.DisplayName)' ($($entry.Id)) to: $destination"
}

Write-Host ''
Write-Host "Done! Installed $($validated.Count) pet(s). Open Codex Pet settings and select your dragon girl (refresh or restart if needed)."
