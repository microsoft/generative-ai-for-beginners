$ErrorActionPreference = "Stop"

Set-Location -LiteralPath $PSScriptRoot

$transcriptFolder = "transcripts_the_ai_show"
$transcriptBucketMinutes = 3
$playlistId = "PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1"
$outputFolder = Join-Path $transcriptFolder "output"

New-Item -ItemType Directory -Path $outputFolder -Force | Out-Null

function Invoke-PrepScript {
    param(
        [Parameter(Mandatory)]
        [string]$ScriptName,
        [string[]]$Arguments = @()
    )

    & python $ScriptName @Arguments
    if ($LASTEXITCODE -ne 0) {
        throw "$ScriptName failed with exit code $LASTEXITCODE."
    }
}

Invoke-PrepScript -ScriptName "transcript_download.py" -Arguments @("-f", $transcriptFolder, "-p", $playlistId)
Invoke-PrepScript -ScriptName "transcript_enrich_speaker.py" -Arguments @("-f", $transcriptFolder)
Invoke-PrepScript -ScriptName "transcript_enrich_bucket.py" -Arguments @("-f", $transcriptFolder, "-m", "$transcriptBucketMinutes")
Invoke-PrepScript -ScriptName "transcript_enrich_summaries.py" -Arguments @("-f", $transcriptFolder)
Invoke-PrepScript -ScriptName "transcript_enrich_embeddings.py" -Arguments @("-f", $transcriptFolder)
Invoke-PrepScript -ScriptName "transcript_enrich_lite.py" -Arguments @("-f", $transcriptFolder)

$fullIndex = Join-Path $outputFolder "master_enriched.json"
if (Test-Path -LiteralPath $fullIndex) {
    Move-Item -LiteralPath $fullIndex -Destination (Join-Path $outputFolder "embedding_index_full_${transcriptBucketMinutes}m.json") -Force
}

$liteIndex = Join-Path $outputFolder "master_enriched_lite.json"
if (Test-Path -LiteralPath $liteIndex) {
    Move-Item -LiteralPath $liteIndex -Destination (Join-Path $outputFolder "embedding_index_${transcriptBucketMinutes}m.json") -Force
}
