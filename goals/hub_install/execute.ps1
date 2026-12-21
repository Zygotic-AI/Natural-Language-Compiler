# Natural Language Compiler — install portable skills (Windows PowerShell 5.1+ / PowerShell 7+).
#Requires -Version 5.1
param(
    [switch]$Global,
    [switch]$Local
)
$ErrorActionPreference = 'Stop'

# ADR 0013 — requirements preflight
$ScriptDirEarly = Split-Path -Parent $MyInvocation.MyCommand.Path
$PlanitMarkerEarly = Join-Path $ScriptDirEarly '..\..\.agents\skills\planit\SKILL.md'
$ReqMissing = [System.Collections.Generic.List[string]]::new()
if (-not (Get-Command python -ErrorAction SilentlyContinue) -and -not (Get-Command py -ErrorAction SilentlyContinue)) {
    $ReqMissing.Add('python (or py launcher)')
}
if (-not (Test-Path -LiteralPath $PlanitMarkerEarly)) {
    if (-not (Get-Command curl.exe -ErrorAction SilentlyContinue) -and -not (Get-Command Invoke-WebRequest -ErrorAction SilentlyContinue)) {
        $ReqMissing.Add('curl or Invoke-WebRequest')
    }
}
if ($ReqMissing.Count -gt 0) {
    Write-Host 'Install cannot continue — missing required tools.' -ForegroundColor Red
    foreach ($m in $ReqMissing) { Write-Host "  What's wrong: missing $m" }
    Write-Host '  Fix: install the tools above, or clone this repo and run install.ps1'
    exit 1
}

function Test-InstallHasKeyboard {
    # Keyboard = an interactive Windows host and not CI. irm | iex always
    # redirects stdin, so a redirected input stream is not the keyboard.
    if ($env:CI) { return $false }
    if (-not [Environment]::UserInteractive) { return $false }
    return $true
}

$Scope = $env:NLC_INSTALL_SCOPE
if ($Local) { $Scope = 'local' }
elseif ($Global) { $Scope = 'global' }
if ($Scope) { $Scope = $Scope.Trim().ToLowerInvariant() }
if (-not $Scope) {
    if (Test-InstallHasKeyboard) {
        Write-Host 'Install where?'
        Write-Host '  global — this user (~/.local/share/nlc, ~/.agents/skills)'
        Write-Host '  local  — this repo (.nlc/hub, ./nlc)'
        $entered = Read-Host 'global or local [local]'
        if ([string]::IsNullOrWhiteSpace($entered)) { $Scope = 'local' } else { $Scope = $entered.Trim().ToLowerInvariant() }
    }
    else {
        $Scope = 'local'
    }
}
if ($Scope -ne 'global' -and $Scope -ne 'local') {
    Write-Host 'Install cannot continue — install place must be global or local.' -ForegroundColor Red
    Write-Host "  What's wrong: got $Scope"
    Write-Host '  Fix: pass -Global or -Local, or set NLC_INSTALL_SCOPE.'
    [Console]::Error.WriteLine('INSTALL:NOT_MET invalid install scope')
    exit 1
}

# Same keyboard test as install scope. CI or a non-interactive host takes Enter defaults.
$Lazy = $true
if (Test-InstallHasKeyboard) {
    $entered = Read-Host 'Lazy-load skills (disable-model-invocation)? Y/n'
    if ($entered) {
        $token = $entered.Trim().ToLowerInvariant()
        if ($token -eq 'n' -or $token -eq 'no') { $Lazy = $false }
    }
}
$LazyText = if ($Lazy) { 'true' } else { 'false' }

$NlcRepoSlug = if ($env:NLC_REPO_SLUG) { $env:NLC_REPO_SLUG } else { 'Zygotic-AI/Natural-Language-Compiler' }
$NlcRawBase = if ($env:NLC_RAW_BASE) { $env:NLC_RAW_BASE } else { "https://raw.githubusercontent.com/$NlcRepoSlug/main" }
$Py = if (Get-Command python -ErrorAction SilentlyContinue) { 'python' } else { 'py' }
$RepoRoot = $null
if ($Scope -eq 'local') {
    if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
        Write-Host 'Install cannot continue — local install needs git to find the current repo.' -ForegroundColor Red
        Write-Host "  What's wrong: missing git"
        Write-Host '  Fix: install git, or pass -Global.'
        [Console]::Error.WriteLine('INSTALL:NOT_MET local install needs git')
        exit 1
    }
    $RepoRoot = (git -C (Get-Location).Path rev-parse --show-toplevel 2>$null)
    if (-not $RepoRoot) {
        Write-Host 'Install cannot continue — local install needs a git repo.' -ForegroundColor Red
        Write-Host "  What's wrong: $(Get-Location) is not inside a git worktree"
        Write-Host '  Fix: cd into the repo, run git init, or pass -Global.'
        [Console]::Error.WriteLine('INSTALL:NOT_MET local install without a repo')
        exit 1
    }
    $RepoRoot = $RepoRoot.Trim()
    $InstallRoot = Join-Path $RepoRoot '.nlc'
    $AgentsSkills = Join-Path $RepoRoot '.agents\skills'
    $CursorSkills = Join-Path $RepoRoot '.cursor\skills'
    $CursorHome = Join-Path $RepoRoot '.cursor'
}
else {
    $InstallRoot = if ($env:NLC_INSTALL_ROOT) { $env:NLC_INSTALL_ROOT } else { Join-Path $env:USERPROFILE '.local\share\nlc' }
    $AgentsSkills = Join-Path $env:USERPROFILE '.agents\skills'
    $CursorSkills = Join-Path $env:USERPROFILE '.cursor\skills'
    $CursorHome = Join-Path $env:USERPROFILE '.cursor'
}
$CursorSkillsRepo = @('bbp-confirmer', 'bbp-proposer', 'bbp-recorder', 'bbp-reviewer', 'interview', 'planit', 'verify')

Write-Host 'Natural Language Compiler — install'
Write-Host "  scope: $Scope"
Write-Host "  lazy-load: $LazyText"
if (Test-InstallHasKeyboard) {
    Write-Host '  keyboard: console'
} else {
    Write-Host '  keyboard: none'
    Write-Host "  no keyboard: not prompting; scope=$Scope lazy-load=$LazyText"
}
Write-Host "  target: $InstallRoot"
Write-Host "  skills: $AgentsSkills"

$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$LocalHub = Join-Path $ScriptDir '..\..'
$PlanitMarker = Join-Path $LocalHub '.agents\skills\planit\SKILL.md'
$SrcRoot = $null
$TempDir = $null

function Invoke-NlcFetchHub {
    param([string[]]$ExtraArgs)
    $Va = @()
    if ($Py -eq 'py') { $Va += '-3' }
    $Va += $FetchScript
    $Va += $ExtraArgs
    & $Py @Va
    if ($LASTEXITCODE -ne 0) { throw 'nlc-fetch-hub failed' }
}

New-Item -ItemType Directory -Path $InstallRoot -Force | Out-Null
New-Item -ItemType Directory -Path $AgentsSkills -Force | Out-Null

if (Test-Path -LiteralPath $PlanitMarker) {
    $SrcRoot = (Resolve-Path $LocalHub).Path
    Write-Host "  source: local repo $SrcRoot"
    $FetchScript = Join-Path $SrcRoot 'tools\nlc-fetch-hub.py'
    Invoke-NlcFetchHub @('--install-root', $InstallRoot, '--from-path', $SrcRoot)
    $SrcRoot = Join-Path $InstallRoot 'hub'
}
else {
    $TempDir = Join-Path ([System.IO.Path]::GetTempPath()) ('nlc-install-' + [guid]::NewGuid().ToString())
    New-Item -ItemType Directory -Path $TempDir -Force | Out-Null
    $ToolDir = Join-Path $TempDir 'nlc-tools'
    New-Item -ItemType Directory -Path $ToolDir -Force | Out-Null
    $files = @('nlc-fetch-hub.py', 'nlc_distribution.py', 'nlc_requirements.py')
    foreach ($f in $files) {
        $url = "$NlcRawBase/tools/$f"
        $dest = Join-Path $ToolDir $f
        if (Get-Command curl.exe -ErrorAction SilentlyContinue) {
            & curl.exe -fsSL $url -o $dest
        }
        else {
            Invoke-WebRequest -Uri $url -OutFile $dest -UseBasicParsing
        }
    }
    $FetchScript = Join-Path $ToolDir 'nlc-fetch-hub.py'
    $fetchArgs = @('--install-root', $InstallRoot, '--repo', $NlcRepoSlug)
    if ($env:NLC_VERSION) {
        $fetchArgs += @('--version', $env:NLC_VERSION)
    }
    elseif ($env:NLC_REF) {
        $ver = $env:NLC_REF -replace '^v', ''
        $fetchArgs += @('--version', $ver)
    }
    Write-Host '  source: release tarball (latest semver unless NLC_VERSION/NLC_REF set)'
    Invoke-NlcFetchHub -ExtraArgs $fetchArgs
    $SrcRoot = Join-Path $InstallRoot 'hub'
}

$SkillsSrc = Join-Path $SrcRoot '.agents\skills'
if (-not (Test-Path -LiteralPath $SkillsSrc)) {
    Write-Error "missing $SkillsSrc"
}

$HubDest = $SrcRoot
$SkillCheckGoal = Join-Path $HubDest 'goals\hub_skill_author_check\execute.ps1'
if (-not (Test-Path -LiteralPath $SkillCheckGoal)) {
    Write-Host 'Install could not confirm installed skills are authored correctly.' -ForegroundColor Red
    Write-Host '  What''s wrong: missing goals/hub_skill_author_check/execute.ps1'
    Write-Host '  Fix: re-run install from a hub that includes the skill-author use-case.'
    [Console]::Error.WriteLine('INSTALL:NOT_MET missing skill author check')
    exit 1
}

function Set-SkillInvocationFlag {
    param([string]$Root)
    if (-not (Test-Path -LiteralPath $Root)) { return }
    $Va = @()
    if ($Py -eq 'py') { $Va += '-3' }
    $Va += '-'
    $Va += $Root
    $Va += $LazyText
    @'
import re
import sys
from pathlib import Path

root = Path(sys.argv[1])
value = "true" if sys.argv[2] == "true" else "false"
if not root.is_dir():
    raise SystemExit(0)
pat = re.compile(r"(?m)^disable-model-invocation:[ \t]*.*$")
for skill in sorted(root.rglob("SKILL.md")):
    if skill.as_posix().endswith("planit/SKILL.md"):
        continue
    text = skill.read_text(encoding="utf-8")
    lines = text.splitlines(keepends=True)
    if not lines or lines[0].strip() != "---":
        continue
    end = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end = i
            break
    if end is None:
        continue
    fm = "".join(lines[1:end])
    if pat.search(fm):
        fm = pat.sub(f"disable-model-invocation: {value}", fm, count=1)
    else:
        if fm and not fm.endswith(("\n", "\r\n")):
            fm += "\n"
        fm += f"disable-model-invocation: {value}\n"
    skill.write_text("".join(lines[:1]) + fm + "".join(lines[end:]), encoding="utf-8")
'@ | & $Py @Va
    if ($LASTEXITCODE -ne 0) { throw 'skill invocation flag rewrite failed' }
}

function Confirm-InstalledPlanitIdentity {
    param([string]$Loaded)
    Write-Host '  verify: installed Planit identity'
    if (-not (Test-Path -LiteralPath $Loaded)) {
        Write-Host 'The installed Planit bytes do not match integrity/planit-skill-registry.json.' -ForegroundColor Red
        [Console]::Error.WriteLine('INSTALL:NOT_MET installed Planit bytes do not match integrity/planit-skill-registry.json')
        exit 1
    }
    $prevHub = $env:NLC_HUB
    $env:NLC_HUB = Join-Path $InstallRoot 'hub'
    $Va = @()
    if ($Py -eq 'py') { $Va += '-3' }
    $Va += (Join-Path $InstallRoot 'hub\tools\nlc.py')
    $Va += 'planit-identity'
    $Va += '--loaded'
    $Va += $Loaded
    & $Py @Va
    $code = $LASTEXITCODE
    if ($null -ne $prevHub) { $env:NLC_HUB = $prevHub } else { Remove-Item Env:NLC_HUB -ErrorAction SilentlyContinue }
    if ($code -ne 0) {
        Write-Host 'The installed Planit bytes do not match integrity/planit-skill-registry.json.' -ForegroundColor Red
        [Console]::Error.WriteLine('INSTALL:NOT_MET installed Planit bytes do not match integrity/planit-skill-registry.json')
        exit 1
    }
}

# ADR 0054: same CLI on the copied hub skills tree, not mixed destination skills.
$SkillsStaging = Join-Path ([System.IO.Path]::GetTempPath()) ('nlc-hub-skills-' + [guid]::NewGuid().ToString())
New-Item -ItemType Directory -Path $SkillsStaging -Force | Out-Null
try {
    Copy-Item -Path (Join-Path $SkillsSrc '*') -Destination $SkillsStaging -Recurse -Force
    Set-SkillInvocationFlag -Root $SkillsStaging
    Write-Host '  verify: skill author checklist'
    & $SkillCheckGoal --root $SkillsStaging
    if ($LASTEXITCODE -ne 0) {
        Write-Host 'Install could not confirm the hub skills copy is authored correctly.' -ForegroundColor Red
        Write-Host "  What's wrong: published skill checklist failed on the hub skills copy (not other skills already in $AgentsSkills)"
        Write-Host '  Fix: repair the hub skills, then re-run install.'
        [Console]::Error.WriteLine('INSTALL:NOT_MET skill author checklist failed')
        exit 1
    }
    Copy-Item -Path (Join-Path $SkillsStaging '*') -Destination $AgentsSkills -Recurse -Force
}
finally {
    if (Test-Path -LiteralPath $SkillsStaging) {
        Remove-Item -LiteralPath $SkillsStaging -Recurse -Force
    }
}

if (Test-Path -LiteralPath $CursorHome) {
    New-Item -ItemType Directory -Path $CursorSkills -Force | Out-Null
    foreach ($skill in $CursorSkillsRepo) {
        $FromCursor = Join-Path $SrcRoot (Join-Path '.cursor\skills' $skill)
        $FromAgents = Join-Path $SkillsSrc $skill
        $From = if (Test-Path -LiteralPath $FromCursor) { $FromCursor } elseif (Test-Path -LiteralPath $FromAgents) { $FromAgents } else { $null }
        if ($From) {
            $Dest = Join-Path $CursorSkills $skill
            if (Test-Path -LiteralPath $Dest) {
                Remove-Item -LiteralPath $Dest -Recurse -Force
            }
            Copy-Item -LiteralPath $From -Destination $Dest -Recurse -Force
            Set-SkillInvocationFlag -Root $Dest
        }
    }
    Write-Host '  cursor: copied repo-local BBP + planit skills'
}

if ($TempDir -and (Test-Path -LiteralPath $TempDir)) {
    Remove-Item -LiteralPath $TempDir -Recurse -Force
}

$CurrentFile = Join-Path $InstallRoot 'current'
if (Test-Path -LiteralPath $CurrentFile) {
    Write-Host "  hub version: $((Get-Content -LiteralPath $CurrentFile -Raw).Trim())"
}

if ($Scope -eq 'local' -and $RepoRoot) {
    $LockPy = Join-Path $HubDest 'tools\nlc_distribution.py'
    $Va = @()
    if ($Py -eq 'py') { $Va += '-3' }
    $Va += '-c'
    $Va += @"
import sys
from pathlib import Path
sys.path.insert(0, r'$HubDest\tools')
from nlc_distribution import read_hub_version, write_project_lock
repo = Path(r'$RepoRoot')
hub = Path(r'$HubDest')
write_project_lock(repo, hub_version=read_hub_version(hub), store='project', store_path='.nlc')
gi = repo / '.gitignore'
extra = ['.nlc/hub', '.nlc/versions/', '.nlc/current']
existing = gi.read_text(encoding='utf-8') if gi.is_file() else ''
add = [line for line in extra if line not in existing.splitlines()]
if add:
    prefix = '' if (not existing or existing.endswith('\n')) else '\n'
    gi.write_text(existing + prefix + '\n'.join(add) + '\n', encoding='utf-8')
"@
    & $Py @Va
    $AdopterNlc = Join-Path $HubDest 'templates\adopter\nlc'
    $DestNlc = Join-Path $RepoRoot 'nlc'
    if (-not (Test-Path -LiteralPath $DestNlc) -and (Test-Path -LiteralPath $AdopterNlc)) {
        Copy-Item -LiteralPath $AdopterNlc -Destination $DestNlc -Force
        Write-Host "  command: $DestNlc"
    }
    $AdopterCmd = Join-Path $HubDest 'templates\adopter\nlc.cmd'
    $DestCmd = Join-Path $RepoRoot 'nlc.cmd'
    if (-not (Test-Path -LiteralPath $DestCmd) -and (Test-Path -LiteralPath $AdopterCmd)) {
        Copy-Item -LiteralPath $AdopterCmd -Destination $DestCmd -Force
    }
}

$AgentsPlanit = Join-Path $AgentsSkills 'planit\SKILL.md'
Confirm-InstalledPlanitIdentity -Loaded $AgentsPlanit
$CursorPlanit = Join-Path $CursorSkills 'planit\SKILL.md'
if (Test-Path -LiteralPath $CursorPlanit) {
    Confirm-InstalledPlanitIdentity -Loaded $CursorPlanit
}

if (-not $env:NLC_SKIP_VERIFY) {
    $Verify = Join-Path $HubDest 'tools\nlc-install-verify.py'
    if (Test-Path -LiteralPath $Verify) {
        Write-Host '  verify: hub file hashes'
        $Py = if (Get-Command python -ErrorAction SilentlyContinue) { 'python' } else { 'py' }
        $Va = @()
        if ($Py -eq 'py') { $Va += '-3' }
        $Va += $Verify
        $Va += $HubDest
        & $Py @Va
        if ($LASTEXITCODE -ne 0) {
            Write-Host 'Install could not verify the compiler file fingerprints.' -ForegroundColor Red
            Write-Host "  What's wrong: hub files do not match published fingerprints"
            Write-Host '  Fix: re-run install from a clean checkout, or repair the hub tree.'
            Write-Host '  Optional: NLC_SKIP_VERIFY=1 only if you accept running an unverified hub.'
            [Console]::Error.WriteLine('INSTALL:NOT_MET hub verify failed')
            exit 1
        }
    }
}

$HubTools = Join-Path $HubDest 'tools'
Write-Host ''
Write-Host 'Done.'
Write-Host ''
Write-Host "Scope: $Scope"
Write-Host "Hub copy (tools, charter): $HubDest"
Write-Host "Portable skills: $AgentsSkills"
Write-Host ''
Write-Host 'Next:'
Write-Host '  Run ./nlc in your app repo (or nlc on PATH). See docs\nlc\MENU.md under hub.'
Write-Host ''
Write-Host "Greenfield scaffold: python $($HubTools)\nlc-init.py $env:USERPROFILE\projects\my-app --name MyApp"
Write-Host ''
$UserBin = Join-Path $env:USERPROFILE '.local\bin'
New-Item -ItemType Directory -Path $UserBin -Force | Out-Null
$NlcCmdSrc = Join-Path $HubDest 'scripts\nlc-launcher.cmd'
if (Test-Path -LiteralPath $NlcCmdSrc) {
    Copy-Item -LiteralPath $NlcCmdSrc -Destination (Join-Path $UserBin 'nlc.cmd') -Force
    $userPath = [Environment]::GetEnvironmentVariable('Path', 'User')
    if ($userPath -notlike "*$UserBin*") {
        [Environment]::SetEnvironmentVariable('Path', "$userPath;$UserBin", 'User')
        Write-Host "  PATH: added $UserBin (new shells)"
    }
    Write-Host "  path command: $(Join-Path $UserBin 'nlc.cmd')"
}
Write-Host 'Verify (in app repo):'
Write-Host '  ./nlc verify'
Write-Host '  ./nlc verify-deep'
