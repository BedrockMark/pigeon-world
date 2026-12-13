# Run from this folder after npm ci. The three visual reels share one audio track.
param(
    [switch] $ReuseReels,
    [switch] $RebuildSound,
    [string] $Python = 'python'
)

$ErrorActionPreference = 'Stop'
function Invoke-FilmTool {
    param([string] $Tool, [string[]] $ToolArgs)
    & $Tool @ToolArgs
    if ($LASTEXITCODE -ne 0) { throw "$Tool failed with exit code $LASTEXITCODE" }
}

Push-Location $PSScriptRoot
try {
    New-Item -ItemType Directory -Path out -Force | Out-Null
    if ($RebuildSound) {
        Invoke-FilmTool $Python @('music.py')
        Invoke-FilmTool ffmpeg @('-y', '-i', 'public/tidepost.wav', '-af', 'volume=2.1dB',
            '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', 'public/tidepost.m4a')
    }

    $reels = [ordered]@{ post = '0-1295'; salt = '1296-2447'; swell = '2448-4319' }
    if (-not $ReuseReels) {
        foreach ($name in $reels.Keys) {
            Invoke-FilmTool '.\node_modules\.bin\remotion.cmd' @(
                'render', 'Tidepost', "out/$name.mp4", "--frames=$($reels[$name])",
                '--crf=15', '--jpeg-quality=96', '--concurrency=5', '--muted')
        }
    }
    $reels.Keys | ForEach-Object { "file '$($_).mp4'" } |
        Set-Content -LiteralPath out/reels.txt -Encoding ascii

    # Remotion's JPEG frames use full-range BT.601. Deliver limited-range BT.709.
    $picture = @('-nostdin', '-loglevel', 'error', '-y', '-f', 'concat',
        '-safe', '0', '-i', 'out/reels.txt')
    $encode = @('-map', '0:v:0', '-vf',
        'scale=in_range=full:out_range=limited:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p',
        '-color_range', 'tv', '-colorspace', 'bt709', '-color_primaries', 'bt709',
        '-color_trc', 'bt709', '-c:v', 'libx264', '-b:v', '3850k', '-preset', 'slow',
        '-passlogfile', 'out/tidepost')
    Invoke-FilmTool ffmpeg ($picture + $encode + @('-pass', '1', '-an', '-f', 'null', '-'))
    Invoke-FilmTool ffmpeg ($picture + @('-i', 'public/tidepost.m4a') + $encode + @(
        '-pass', '2', '-map', '1:a:0', '-c:a', 'copy', '-movflags', '+faststart',
        '-metadata', 'title=听潮邮局', 'out/Tide-Post-Office.mp4'))
} finally {
    Pop-Location
}
