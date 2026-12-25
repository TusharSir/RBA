```bat
@echo off
setlocal EnableExtensions DisableDelayedExpansion
title Credence - RBA GitHub Push V3

rem ============================================================
rem CREDENCE - SAFE GITHUB PUSH V3
rem Project: RBA Selenium Pytest Framework
rem Supports existing master/main branches
rem No force push, no repository reset, no history deletion
rem ============================================================

cmd.exe /d /c exit 0
pushd "%~dp0"
if errorlevel 1 (
    echo ERROR: Cannot open BAT file directory.
    pause
    exit /b 1
)

setlocal EnableDelayedExpansion
set "RESULT=1"

echo.
echo ============================================================
echo             RBA - GITHUB PUSH AUTOMATION V3
echo ============================================================
echo.
echo Project folder:
cd
echo.

git --version
if errorlevel 1 goto GitError

rem ------------------------------------------------------------
rem STEP 1: VERIFY REPOSITORY
rem ------------------------------------------------------------

echo.
echo [1/7] Checking local Git repository...

git rev-parse --is-inside-work-tree >nul 2>&1
if errorlevel 1 (
    echo ERROR: This folder is not an existing Git repository.
    echo Open the correct RBA project folder.
    goto Finish
)

for /f "delims=" %%R in ('git rev-parse --show-toplevel 2^>nul') do set "ROOT=%%R"

echo Repository root: !ROOT!

set "BRANCH="
for /f "delims=" %%B in ('git branch --show-current 2^>nul') do set "BRANCH=%%B"

if not defined BRANCH (
    echo ERROR: No active branch or detached HEAD detected.
    git status
    goto Finish
)

echo Active branch: !BRANCH!

git rev-parse --verify HEAD >nul 2>&1
if errorlevel 1 (
    echo ERROR: No initial commit exists.
    echo Create an initial commit before using this push script.
    goto Finish
)

if exist ".git\MERGE_HEAD" (
    echo ERROR: A previous merge is still in progress.
    echo Resolve conflicts, stage resolved files and complete the merge.
    echo Then run this script again.
    goto Finish
)

rem ------------------------------------------------------------
rem STEP 2: GITHUB REMOTE
rem ------------------------------------------------------------

echo.
echo [2/7] Configuring GitHub remote...

set "OLD_REMOTE="
for /f "delims=" %%R in ('git remote get-url origin 2^>nul') do set "OLD_REMOTE=%%R"

if defined OLD_REMOTE (
    echo Existing GitHub remote: !OLD_REMOTE!
) else (
    echo No origin remote is configured.
)

set "REPO_URL="
set /p "REPO_URL=Enter GitHub repository URL: "

if not defined REPO_URL (
    set "REPO_URL=!OLD_REMOTE!"
)

if not defined REPO_URL (
    echo ERROR: Repository URL is required.
    goto Finish
)

if /i "!REPO_URL:~0,19!"=="https://github.com/" goto RemoteValidated
if /i "!REPO_URL:~0,15!"=="git@github.com:" goto RemoteValidated

echo ERROR: Enter a valid GitHub HTTPS or SSH URL.
goto Finish

:RemoteValidated

if not defined OLD_REMOTE goto AddRemote

if /i "!OLD_REMOTE!"=="!REPO_URL!" (
    echo Existing origin is correct.
    goto IdentitySetup
)

echo.
echo Old remote: !OLD_REMOTE!
echo New remote: !REPO_URL!

choice /c YN /n /m "Change origin URL? [Y/N]: "
if errorlevel 2 goto Cancelled

git remote set-url origin "!REPO_URL!"
if errorlevel 1 goto GitError
goto IdentitySetup

:AddRemote
git remote add origin "!REPO_URL!"
if errorlevel 1 goto GitError

rem ------------------------------------------------------------
rem STEP 3: LOCAL GIT IDENTITY
rem ------------------------------------------------------------

:IdentitySetup

echo.
echo [3/7] Checking Git commit identity...

set "GIT_NAME="
set "GIT_EMAIL="

for /f "delims=" %%N in ('git config user.name 2^>nul') do set "GIT_NAME=%%N"
for /f "delims=" %%E in ('git config user.email 2^>nul') do set "GIT_EMAIL=%%E"

echo Current name: !GIT_NAME!
echo Current email: !GIT_EMAIL!

set "NEW_NAME="
set /p "NEW_NAME=Enter Git author name (blank = keep existing): "

if defined NEW_NAME (
    git config --local user.name "!NEW_NAME!"
    if errorlevel 1 goto GitError
)

set "NEW_EMAIL="
set /p "NEW_EMAIL=Enter Git author email (blank = keep existing): "

if defined NEW_EMAIL (
    git config --local user.email "!NEW_EMAIL!"
    if errorlevel 1 goto GitError
)

git var GIT_AUTHOR_IDENT
if errorlevel 1 (
    echo ERROR: Git author name or email is not configured.
    goto Finish
)

rem ------------------------------------------------------------
rem STEP 4: REVIEW PROJECT FILES
rem ------------------------------------------------------------

echo.
echo [4/7] Reviewing project files...

echo.
echo Current Git status:
git status --short
if errorlevel 1 goto GitError

echo.
echo IMPORTANT:
echo Check for passwords, tokens and sensitive test data.
echo Files excluded by .gitignore will not be staged.
echo Existing tracked files are also subject to Git ignore rules.

echo.
choice /c YN /n /m "Continue and stage all project changes? [Y/N]: "
if errorlevel 2 goto Cancelled

rem ------------------------------------------------------------
rem STEP 5: STAGE AND VERIFY
rem ------------------------------------------------------------

echo.
echo [5/7] Staging new and modified files...

git add -A
if errorlevel 1 goto GitError

echo.
echo Staged file summary:
git diff --cached --stat
if errorlevel 1 goto GitError

echo.
echo Complete staged file list:
git diff --cached --name-status
if errorlevel 1 goto GitError

git diff --cached --quiet

if errorlevel 2 goto GitError
if errorlevel 1 goto CommitChanges

echo.
echo No new staged changes found.
echo Checking existing commits...

git rev-parse --verify HEAD >nul 2>&1
if errorlevel 1 (
    echo ERROR: No existing commit found.
    goto Finish
)

goto FetchRemote

:CommitChanges

echo.
echo [6/7] Creating commit...

set "MESSAGE=Update RBA automation project"
set /p "CUSTOM_MESSAGE=Enter commit message [press Enter for default]: "

if defined CUSTOM_MESSAGE set "MESSAGE=!CUSTOM_MESSAGE!"

echo.
echo Commit message: !MESSAGE!

choice /c YN /n /m "Confirm commit? [Y/N]: "
if errorlevel 2 goto Cancelled

git commit -m "!MESSAGE!"
if errorlevel 1 goto GitError

rem ------------------------------------------------------------
rem STEP 7: FETCH, MERGE AND PUSH
rem ------------------------------------------------------------

:FetchRemote

echo.
echo [7/7] Synchronizing with GitHub...

echo.
echo Fetching remote history...

git fetch origin
if errorlevel 1 (
    echo ERROR: GitHub fetch failed.
    echo Check internet, authentication and repository access.
    goto Finish
)

git show-ref --verify --quiet "refs/remotes/origin/!BRANCH!"
if errorlevel 1 goto PushToGitHub

echo.
echo Remote branch !BRANCH! exists.
echo Checking remote changes...

git merge --no-edit "origin/!BRANCH!"
if errorlevel 1 (
    echo.
    echo ERROR: Merge could not be completed.
    echo.
    echo If conflicts occurred:
    echo 1. Open the project in PyCharm.
    echo 2. Resolve all merge conflicts.
    echo 3. Run git add on resolved files.
    echo 4. Run git commit to complete the merge.
    echo 5. Run this BAT file again.
    echo.
    echo Do not use force push.
    goto Finish
)

:PushToGitHub

echo.
echo ============================================================
echo                  FINAL PUSH REVIEW
echo ============================================================

echo.
echo Branch:
git branch --show-current

echo.
echo Remote:
git remote -v

echo.
echo Latest commit:
git log -1 --oneline

echo.
echo Repository status:
git status -sb

echo.
echo WARNING:
echo The following action uploads committed history to GitHub.
echo Check that no secrets are present in the commits.
echo No force push will be used.

choice /c YN /n /m "Confirm GitHub PUSH? [Y/N]: "
if errorlevel 2 goto Cancelled

echo.
echo Uploading files to GitHub...

git push -u origin "!BRANCH!"

if errorlevel 1 (
    echo.
    echo PUSH FAILED.
    echo Check GitHub authentication, permissions or remote changes.
    echo No force push was performed.
    goto Finish
)

echo.
echo ============================================================
echo             GITHUB PUSH SUCCESSFUL
echo ============================================================

echo.
echo Final repository status:
git status -sb

echo.
echo Your project has been pushed successfully.

set "RESULT=0"
goto Finish

rem ------------------------------------------------------------
rem CANCEL AND ERROR HANDLING
rem ------------------------------------------------------------

:Cancelled

echo.
echo OPERATION CANCELLED.
echo No push was performed.
set "RESULT=0"
goto Finish

:GitError

echo.
echo ERROR: A Git command failed.
echo Review the error message above.
goto Finish

:Finish

echo.
echo ============================================================
echo                    PROCESS FINISHED
echo ============================================================
echo.

pause
popd
exit /b !RESULT!
```