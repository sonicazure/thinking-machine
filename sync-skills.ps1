<#
.SYNOPSIS
    将 D:\Coding Project\thinking-machines\skills\ 下的全部 Skill 同步至 AI 工作台全局 skills 目录。
.DESCRIPTION
    默认采用 NTFS Directory Junction（目录联接）模式：单一真源在 D 盘仓库，修改即时生效，无需重复同步。
    也可传入 -Mode Copy 执行镜像复制，或通过 -TargetDir 同步到其他 AI 工作台目录。
.EXAMPLE
    .\sync-skills.ps1
    .\sync-skills.ps1 -Mode Copy
    .\sync-skills.ps1 -TargetDir "$env:USERPROFILE\.codex\skills"
#>
[CmdletBinding()]
param(
    [ValidateSet("Junction", "Copy")]
    [string]$Mode = "Junction",

    [string]$TargetDir = "$env:USERPROFILE\.gemini\config\skills",

    [switch]$WhatIfOnly
)

$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$SkillsSourceRoot = Join-Path $RepoRoot "skills"

if (-not (Test-Path -LiteralPath $SkillsSourceRoot)) {
    throw "未找到真源技能目录：$SkillsSourceRoot"
}

if (-not (Test-Path -LiteralPath $TargetDir)) {
    if ($WhatIfOnly) {
        Write-Host "[预览] 将创建目标目录: $TargetDir"
    } else {
        New-Item -ItemType Directory -Path $TargetDir -Force | Out-Null
    }
}

$skillDirs = Get-ChildItem -LiteralPath $SkillsSourceRoot -Directory | Where-Object {
    Test-Path -LiteralPath (Join-Path $_.FullName "SKILL.md")
}

if ($skillDirs.Count -eq 0) {
    Write-Warning "在 $SkillsSourceRoot 下未发现包含 SKILL.md 的技能目录。"
    exit 0
}

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "真源目录: $SkillsSourceRoot"
Write-Host "目标目录: $TargetDir"
Write-Host "同步模式: $Mode"
Write-Host "发现技能: $($skillDirs.Name -join ', ')"
Write-Host "========================================" -ForegroundColor Cyan

foreach ($skill in $skillDirs) {
    $srcPath = $skill.FullName
    $dstPath = Join-Path $TargetDir $skill.Name

    if ($WhatIfOnly) {
        Write-Host "[预览] [$($skill.Name)] $dstPath -> $srcPath ($Mode)"
        continue
    }

    if (Test-Path -LiteralPath $dstPath) {
        $existing = Get-Item -LiteralPath $dstPath -Force
        if ($existing.LinkType -eq "Junction" -or $existing.Attributes -band [IO.FileAttributes]::ReparsePoint) {
            # 删除旧联接点本身，绝不触碰目标源内容
            [System.IO.Directory]::Delete($dstPath)
        } else {
            Remove-Item -LiteralPath $dstPath -Recurse -Force
        }
    }

    if ($Mode -eq "Junction") {
        New-Item -ItemType Junction -Path $dstPath -Target $srcPath | Out-Null
        $verify = Get-Item -LiteralPath $dstPath -Force
        $ok = (Test-Path -LiteralPath (Join-Path $dstPath "SKILL.md")) -and ($verify.LinkType -eq "Junction")
        Write-Host "[OK] Junction 已建立: $dstPath -> $($verify.Target) (SKILL.md可读=$ok)" -ForegroundColor Green
    } else {
        Copy-Item -LiteralPath $srcPath -Destination $dstPath -Recurse -Force
        $sCount = (Get-ChildItem -LiteralPath $srcPath -Recurse -File).Count
        $dCount = (Get-ChildItem -LiteralPath $dstPath -Recurse -File).Count
        Write-Host "[OK] Copy 已完成: $dstPath (源文件=$sCount, 目标文件=$dCount)" -ForegroundColor Green
    }
}

Write-Host "`n全部同步与核验完成。注：若新增了 Skill 或修改了 SKILL.md 头部的 name/description，请新开对话使其生效。" -ForegroundColor Yellow
