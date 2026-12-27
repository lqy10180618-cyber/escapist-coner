param(
 [Parameter(Mandatory=$true)][string]$BackupJson,
 [string]$RepoPath=(Get-Location).Path
)
$ErrorActionPreference="Stop"
$repo=(Resolve-Path $RepoPath).Path
$extractor=Join-Path $PSScriptRoot "extract_posters.py"
if(-not (Test-Path $BackupJson)){throw "Backup JSON not found: $BackupJson"}
if(-not (Test-Path (Join-Path $repo ".git"))){throw "RepoPath is not a Git repository: $repo"}
python $extractor $BackupJson --output-dir (Join-Path $repo "posters") --manifest (Join-Path $repo "posters\manifest.json")
if($LASTEXITCODE -ne 0){throw "Poster extraction failed"}
Push-Location $repo
try{
 git add posters
 git commit -m "Update movie poster assets"
 if($LASTEXITCODE -ne 0){throw "Git commit failed or there are no changes"}
 git push origin main
 if($LASTEXITCODE -ne 0){throw "Git push failed; check GitHub login and branch"}
}finally{Pop-Location}
