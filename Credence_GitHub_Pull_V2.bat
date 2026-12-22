@echo off
setlocal EnableExtensions DisableDelayedExpansion
title Credence - GitHub Clone and Pull V2
set "BASE_FOLDER=%~dp0"
setlocal EnableDelayedExpansion
set "RESULT=1"
set "PUSHD_DONE=0"

echo ============================================================
echo          CREDENCE - GIT CLONE AND PULL V2
echo ============================================================
echo.
git --version
if errorlevel 1 (
    echo ERROR: Install Git for Windows and try again.
    goto Finish
)

echo.
echo Enter an existing local folder path.
echo Press Enter to use the folder containing this BAT file.
echo Default: !BASE_FOLDER!
set "LOCAL_FOLDER="
set /p "LOCAL_FOLDER=Local folder: "
if not defined LOCAL_FOLDER set "LOCAL_FOLDER=!BASE_FOLDER!"
set "LOCAL_FOLDER=!LOCAL_FOLDER:"=!"

rem Reset inherited ERRORLEVEL before changing directories.
cmd.exe /d /c exit 0
pushd "!LOCAL_FOLDER!"
if errorlevel 1 (
    echo ERROR: Local folder not found or cannot be opened.
    goto Finish
)
set "PUSHD_DONE=1"
echo.
echo Selected folder:
cd

rem Use pull for an existing repository root; otherwise use clone.
if exist ".git" goto PullExisting
git rev-parse --show-toplevel >nul 2>&1
if errorlevel 1 goto CloneNew
echo.
echo This folder is inside the following parent repository
git rev-parse --show-toplevel
echo A separate clone here may appear as an untracked folder in the parent.
echo Do not stage the nested repository in the parent.
echo For an existing clone, select its own project folder on the next run.
echo To choose another folder, press N at the clone confirmation and restart.

:CloneNew
echo.
echo MODE: CLONE NEW REPOSITORY
echo A new project subfolder will be created in the selected folder.
echo No existing folder will be overwritten.
echo.

:AskURL
set "REPO_URL="
set /p "REPO_URL=Enter GitHub repository URL: "
if not defined REPO_URL goto AskURL
set "REPO_URL=!REPO_URL:"=!"
if /i "!REPO_URL:~0,19!"=="https://github.com/" goto AskBranch
if /i "!REPO_URL:~0,15!"=="git@github.com:" goto AskBranch
echo Enter a GitHub HTTPS or SSH repository URL.
goto AskURL

:AskBranch
set "BRANCH="
set /p "BRANCH=Branch name [Enter for repository default]: "
if not defined BRANCH goto CloneReview
git check-ref-format --branch "!BRANCH!" >nul 2>&1
if errorlevel 1 (
    echo Invalid branch name.
    goto AskBranch
)

:CloneReview
echo.
echo Repository: !REPO_URL!
if defined BRANCH echo Branch: !BRANCH!
if not defined BRANCH echo Branch: repository default
echo Destination parent folder:
cd
echo.
choice /c YN /n /m "Clone repository into a new subfolder? [Y/N]: "
if errorlevel 2 goto Cancelled
if not errorlevel 1 goto Cancelled

if defined BRANCH goto CloneBranch
echo ^> git clone "!REPO_URL!"
git clone -- "!REPO_URL!"
if errorlevel 1 goto CloneFailed
goto CloneSuccess

:CloneBranch
echo ^> git clone --branch "!BRANCH!" "!REPO_URL!"
git clone --branch "!BRANCH!" -- "!REPO_URL!"
if errorlevel 1 goto CloneFailed

:CloneSuccess
echo.
echo ============================================================
echo                 CLONE COMPLETED SUCCESSFULLY
echo ============================================================
echo For future pulls, select the new project subfolder inside this folder
cd
set "RESULT=0"
goto Finish

:PullExisting
echo.
echo MODE: PULL EXISTING REPOSITORY
git rev-parse --is-inside-work-tree >nul 2>&1
if errorlevel 1 goto GitError

set "BRANCH="
for /f "delims=" %%B in ('git symbolic-ref --quiet --short HEAD 2^>nul') do set "BRANCH=%%B"
if not defined BRANCH (
    echo ERROR: No active local branch. Check out a branch first.
    goto Finish
)
echo Current branch: !BRANCH!

rem Show the actual remote configuration and local file changes.
echo.
echo [1/4] Checking repository and local status...
git remote -v
if errorlevel 1 goto GitError
git status -sb
if errorlevel 1 goto GitError

rem Do not pull over modified or staged tracked files.
git diff --quiet --no-ext-diff
if errorlevel 2 goto GitError
if errorlevel 1 goto LocalChanges
git diff --cached --quiet --no-ext-diff
if errorlevel 2 goto GitError
if errorlevel 1 goto LocalChanges

echo.
echo [2/4] Checking upstream branch...
set "UPSTREAM="
for /f "delims=" %%U in ('git rev-parse --abbrev-ref --symbolic-full-name @{u} 2^>nul') do set "UPSTREAM=%%U"
if defined UPSTREAM (
    echo Tracking branch: !UPSTREAM!
    goto PullReview
)

rem If the current branch has no upstream, use origin and ask for its branch.
set "ORIGIN="
for /f "delims=" %%R in ('git remote get-url origin 2^>nul') do set "ORIGIN=%%R"
if not defined ORIGIN (
    echo ERROR: No origin remote and no tracking branch are configured.
    echo Configure the correct repository URL before pulling.
    goto Finish
)
echo Origin: !ORIGIN!
echo No upstream is configured.
set "REMOTE_BRANCH=!BRANCH!"
set /p "REMOTE_BRANCH=Remote branch name (Enter for current branch): "
git check-ref-format --branch "!REMOTE_BRANCH!" >nul 2>&1
if errorlevel 1 (
    echo ERROR: Invalid remote branch name.
    goto Finish
)
echo Remote branch to pull: origin/!REMOTE_BRANCH!

:PullReview
echo.
echo [3/4] FINAL PULL CONFIRMATION
echo.
echo Local branch: !BRANCH!
if defined UPSTREAM echo Pull from: !UPSTREAM!
if not defined UPSTREAM echo Pull from: origin/!REMOTE_BRANCH!
echo.
echo Only fast-forward updates are allowed.
echo No force reset, automatic stash, or merge commit will be performed.
choice /c YN /n /m "Pull latest changes now? [Y/N]: "
if errorlevel 2 goto Cancelled
if not errorlevel 1 goto Cancelled

if not defined UPSTREAM goto PullExplicit
echo ^> git pull --no-rebase --no-autostash --ff-only
git pull --no-rebase --no-autostash --ff-only
if errorlevel 1 goto PullFailed
goto PullSuccess

:PullExplicit
echo ^> git pull --no-rebase --no-autostash --ff-only origin "!REMOTE_BRANCH!"
git pull --no-rebase --no-autostash --ff-only origin "!REMOTE_BRANCH!"
if errorlevel 1 goto PullFailed

:PullSuccess
echo.
echo [4/4] Final status
git status -sb
if errorlevel 1 goto GitError
git --no-pager log -1 --oneline
echo.
echo ============================================================
echo                 PULL COMPLETED SUCCESSFULLY
echo ============================================================
echo Review the final status above for any local commits ahead of the remote.
set "RESULT=0"
goto Finish

:LocalChanges
echo.
echo STOPPED: Modified or staged tracked files were found.
echo Commit or safely stash your changes, then run this BAT file again.
echo No changes were discarded.
goto Finish

:CloneFailed
echo.
echo CLONE FAILED. Check GitHub URL, internet, access and destination folder.
goto Finish

:PullFailed
echo.
echo PULL FAILED. Review the Git error above.
echo The remote may have changed, or local and remote histories may differ.
echo Resolve the issue manually. No force reset was run.
goto Finish

:GitError
echo.
echo ERROR: A Git command failed. Review the output above.
goto Finish

:Cancelled
echo.
echo CANCELLED. No clone or pull was performed.
set "RESULT=0"

:Finish
echo.
pause
if "!PUSHD_DONE!"=="1" popd
exit /b !RESULT!
