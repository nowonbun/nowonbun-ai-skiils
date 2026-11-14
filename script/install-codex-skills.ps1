param(
    [string]$TargetDir = "C:\Users\nowonbun\",
    [string]$SourceRoot = "D:\work\nowonbun-ai-skills",
    [string]$SkillSourceDir = "codex-skills"
)
$ErrorActionPreference = 'Stop'
# Python 3.11+ 공통 구현이 패키지·공유 자료와 기존 설정을 함께 검증합니다.
$python = Get-Command python -ErrorAction Stop
& $python.Source -X utf8 (Join-Path $PSScriptRoot 'install_codex_skills.py') --source-root $SourceRoot --target-dir $TargetDir --skill-source-dir $SkillSourceDir
exit $LASTEXITCODE
