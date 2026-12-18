<#
.SYNOPSIS
PowerShell runner for standalone skill repository pro-promotion-brag-doc-packet.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/pro-promotion-brag-doc-packet'
)

$ErrorActionPreference = 'Stop'
$SkillId = '481'
$SkillSlug = 'pro-promotion-brag-doc-packet'
$RepoUrl = 'https://github.com/vbc-official/pro-promotion-brag-doc-packet.git'

$RequiredInputs = @(
    @{ Field = 'Raw Work History / Notes'; Detail = 'List of shipped projects, incident responses, mentorship, docs, and feedback from the review period.' },
    @{ Field = 'Current & Target Level Rubric'; Detail = 'Company career ladder expectations (or standard industry equivalents) for current vs. next level.' },
    @{ Field = 'Review Cycle Timeline'; Detail = 'Upcoming calibration/review date and required packet format or length limits.' },
    @{ Field = 'Peer & Stakeholder Feedback'; Detail = 'Saved Slack/email praise, 360 feedback snippets, or cross-functional partner quotes.' }
)
$Checklist = @(
    'Reusable continuous Brag Document markdown template.',
    'Synthesized 1-to-2 page promotion or annual review packet.',
    'Rubric gap analysis identifying any missing next-level evidence.',
    'Manager alignment 1:1 agenda and peer reviewer prompt template.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Maintaining a Continuous Brag Document for Promotions and Raises'
            Category = 'Career, Productivity & Creator'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
