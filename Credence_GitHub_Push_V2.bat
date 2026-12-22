@echo off
setlocal EnableExtensions DisableDelayedExpansion
title Credence - GitHub Project Push V2

rem Run in the folder where this BAT file is saved, not the launch folder.
rem Reset an inherited error level before the folder check.
cmd.exe /d /c exit 0
pushd "%~dp0"
if errorlevel 1 (
    echo ERROR: Unable to open the project folder.
    pause
    exit /b 1
)
setlocal EnableDelayedExpansion
set "RESULT=1"

echo ============================================================
echo          CREDENCE - GIT PROJECT UPLOAD V2
echo ============================================================
echo.
echo Project folder:
cd
echo.
git --version
if errorlevel 1 (
    echo ERROR: Git is not installed or is not available in PATH.
    goto Finish
)

echo.
echo This script sets the GLOBAL Git name and email.
echo This affects your default commit identity for other repositories.
echo It does not sign in to GitHub or grant repository access.
echo.

:AskRepository
set "REPO_URL="
set /p "REPO_URL=Enter Git repository URL: "
if not defined REPO_URL (
    echo Repository URL is required.
    goto AskRepository
)
rem Accept standard GitHub HTTPS or SSH clone URLs, without passwords/tokens.
if /i "!REPO_URL:~0,19!"=="https://github.com/" goto AskName
if /i "!REPO_URL:~0,15!"=="git@github.com:" goto AskName
echo Enter a GitHub HTTPS or SSH repository URL.
goto AskRepository

:AskName
set "GIT_NAME="
set /p "GIT_NAME=Enter your Git username or display name: "
if not defined GIT_NAME goto AskName

:AskEmail
set "GIT_EMAIL="
set /p "GIT_EMAIL=Enter your Git email address: "
if not defined GIT_EMAIL goto AskEmail

echo.
echo [1/7] Initializing or checking local repository...
if exist ".git" goto CheckRepo
rem Prevent accidentally staging files in a parent repository.
git rev-parse --is-inside-work-tree >nul 2>&1
if not errorlevel 1 (
    echo ERROR: This folder is already inside another Git repository.
    echo Move this BAT file to the intended repository root.
    goto Finish
)

set "BRANCH=master"
set /p "BRANCH=Initial branch name [master]: "
git check-ref-format --branch "!BRANCH!" >nul 2>&1
if errorlevel 1 (
    echo ERROR: Invalid branch name.
    goto Finish
)
echo ^> git init -b "!BRANCH!"
git init -b "!BRANCH!"
if errorlevel 1 goto GitError

:CheckRepo
git rev-parse --is-inside-work-tree >nul 2>&1
if errorlevel 1 goto GitError
set "BRANCH="
for /f "delims=" %%B in ('git symbolic-ref --quiet --short HEAD 2^>nul') do set "BRANCH=%%B"
if not defined BRANCH (
    echo ERROR: No active branch. Check out a branch and run again.
    goto Finish
)
echo Current branch: !BRANCH!

echo.
echo [2/7] Configuring origin...
set "OLD_REMOTE="
for /f "delims=" %%R in ('git remote get-url origin 2^>nul') do set "OLD_REMOTE=%%R"
if not defined OLD_REMOTE goto AddRemote
if "!OLD_REMOTE!"=="!REPO_URL!" (
    echo Origin is already configured.
    goto ConfigureIdentity
)
echo Existing origin: !OLD_REMOTE!
echo Requested origin: !REPO_URL!
choice /c YN /n /m "Change origin to the new URL? [Y/N]: "
if errorlevel 2 goto Cancelled
if not errorlevel 1 goto Cancelled
git remote set-url origin "!REPO_URL!"
if errorlevel 1 goto GitError
goto ConfigureIdentity

:AddRemote
echo ^> git remote add origin "!REPO_URL!"
git remote add origin "!REPO_URL!"
if errorlevel 1 goto GitError

:ConfigureIdentity
echo.
echo [3/7] Setting global Git identity...
echo ^> git config --global user.name "!GIT_NAME!"
git config --global user.name "!GIT_NAME!"
if errorlevel 1 goto GitError
echo ^> git config --global user.email "!GIT_EMAIL!"
git config --global user.email "!GIT_EMAIL!"
if errorlevel 1 goto GitError

echo Global Git identity:
git config --global --get user.name
git config --global --get user.email
echo Effective identity for this commit:
git var GIT_AUTHOR_IDENT
if errorlevel 1 goto GitError

rem A per-repository setting can override the global name or email.
set "EFFECTIVE_NAME="
set "EFFECTIVE_EMAIL="
for /f "delims=" %%N in ('git config --get user.name') do set "EFFECTIVE_NAME=%%N"
for /f "delims=" %%E in ('git config --get user.email') do set "EFFECTIVE_EMAIL=%%E"
if not "!EFFECTIVE_NAME!"=="!GIT_NAME!" goto LocalIdentity
if not "!EFFECTIVE_EMAIL!"=="!GIT_EMAIL!" goto LocalIdentity
goto IgnoreSetup

:LocalIdentity
echo WARNING: A repository setting overrides the global identity.
choice /c YN /n /m "Set the requested name and email in this repository too? [Y/N]: "
if errorlevel 2 goto Cancelled
if not errorlevel 1 goto Cancelled
git config --local user.name "!GIT_NAME!"
if errorlevel 1 goto GitError
git config --local user.email "!GIT_EMAIL!"
if errorlevel 1 goto GitError

:IgnoreSetup
echo.
echo [4/7] Reviewing files...
if exist ".gitignore" goto StageReview
echo No .gitignore file found.
echo Recommended exclusions: IDE files, Python cache, virtual environments,
echo generated reports, logs, screenshots and local environment files.
choice /c YN /n /m "Create the recommended Python QA .gitignore? [Y/N]: "
if errorlevel 2 goto StageReview
if not errorlevel 1 goto StageReview
rem CHOICE returns 1 for Yes. Reset it before checking file creation.
cmd.exe /d /c exit 0
(
    echo # Python cache and virtual environments
    echo __pycache__/
    echo *.pyc
    echo *.pyo
    echo .pytest_cache/
    echo .venv/
    echo venv/
    echo # IDE settings
    echo /.idea/
    echo /.vscode/
    echo # Generated QA artifacts
    echo /AllureReports/
    echo /HTMLReports/
    echo /Logs/
    echo /Screenshots/
    echo /Installation_Report.txt
    echo # Local environment files
    echo .env
    echo .env.*
) > ".gitignore"
if errorlevel 1 goto IgnoreError
if not exist ".gitignore" goto IgnoreError
findstr /x /l /c:"__pycache__/" ".gitignore" >nul
if errorlevel 1 goto IgnoreError
echo Created .gitignore.
echo Already tracked files are not removed automatically.

:StageReview
echo.
echo IMPORTANT: Check that config files, test data, logs and screenshots
echo contain no real passwords, access tokens or personal information.
echo Only files not excluded by Git are staged.
git status --short
if errorlevel 1 goto GitError
echo.
choice /c YN /n /m "Stage all displayed changes? [Y/N]: "
if errorlevel 2 goto Cancelled
if not errorlevel 1 goto Cancelled

echo.
echo [5/7] Adding files...
echo ^> git add -A
git add -A
if errorlevel 1 goto GitError
echo ^> git status
git status
if errorlevel 1 goto GitError
git diff --cached --stat --no-ext-diff
if errorlevel 1 goto GitError

git diff --cached --quiet
if errorlevel 2 goto GitError
if errorlevel 1 goto CommitChanges
echo No new staged changes. Checking existing commits.
git rev-parse --verify HEAD >nul 2>&1
if errorlevel 1 (
    echo ERROR: There are no files to commit and no existing commits.
    goto Finish
)
goto PushReview

:CommitChanges
echo.
echo [6/7] Committing files...
set "MESSAGE=Update project files"
set /p "MESSAGE=Enter commit message [Update project files]: "
choice /c YN /n /m "Commit the staged files? [Y/N]: "
if errorlevel 2 goto Cancelled
if not errorlevel 1 goto Cancelled
echo ^> git commit -m "!MESSAGE!"
git commit -m "!MESSAGE!"
if errorlevel 1 goto GitError

:PushReview
echo.
echo [7/7] FINAL PUSH CONFIRMATION
echo ============================================================
echo Branch: !BRANCH!
echo Actual remote destination:
git remote -v
if errorlevel 1 goto GitError
echo.
echo Latest local commit:
git log -1 --oneline
if errorlevel 1 goto GitError
echo.
git status -sb
if errorlevel 1 goto GitError
echo.
echo WARNING: Push uploads committed history on this branch to origin.
echo Any secrets in earlier commits may also be uploaded.
echo No force push or automatic merge will be performed.
choice /c YN /n /m "Do you want to PUSH to GitHub now? [Y/N]: "
if errorlevel 2 goto Cancelled
if not errorlevel 1 goto Cancelled
echo.
echo [SYNC] Fetching the latest GitHub history before pushing...
echo ^> git fetch origin
git fetch origin
if errorlevel 1 (
    echo.
    echo ERROR: Could not fetch from GitHub. Check internet access and GitHub authentication.
    goto Finish
)

git show-ref --verify --quiet "refs/remotes/origin/!BRANCH!"
if errorlevel 1 goto PushAfterSync

echo A remote branch named "!BRANCH!" exists.
echo Integrating its commits with your local branch...
echo ^> git merge --no-edit --allow-unrelated-histories "origin/!BRANCH!"
git merge --no-edit --allow-unrelated-histories "origin/!BRANCH!"
if errorlevel 1 (
    echo.
    echo MERGE NEEDS ATTENTION.
    echo Git could not automatically combine the local and GitHub changes.
    echo Resolve the conflicts in PyCharm, then run this BAT file again.
    echo Do not use force push.
    goto Finish
)

:PushAfterSync
echo.
echo ^> git push -u origin "!BRANCH!"
git push -u origin "!BRANCH!"
if errorlevel 1 (
    echo.
    echo PUSH FAILED. Check GitHub login, write access, branch and remote status.
    echo No force push was performed.
    goto Finish
)
echo.
echo ============================================================
echo                 PUSH COMPLETED SUCCESSFULLY
echo ============================================================
git status -sb
set "RESULT=0"
goto Finish

:Cancelled
echo.
echo CANCELLED. No push was performed.
echo Any local configuration, staged files or commits remain unchanged by cancellation.
set "RESULT=0"
goto Finish

:IgnoreError
echo.
echo ERROR: Unable to create or verify .gitignore. Check folder permissions.
goto Finish

:GitError
echo.
echo ERROR: A Git command failed. Review the message above.
echo The script has stopped without pushing.

:Finish
echo.
pause
popd
exit /b !RESULT!
