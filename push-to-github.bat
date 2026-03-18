@echo off
echo ========================================
echo Smart PMPML - GitHub Push Script
echo ========================================
echo.
echo This script will push your project to:
echo https://github.com/oshanmitkari/SMART_PMPML_WEBSITE
echo.
pause

echo.
echo [1/8] Initializing Git repository...
git init
if %errorlevel% neq 0 (
    echo ERROR: Git initialization failed!
    pause
    exit /b 1
)

echo.
echo [2/8] Configuring Git user...
git config --global user.name "Oshan Mitkari"
git config --global user.email "oshanmitkari778@gmail.com"
echo Git configured with: oshanmitkari778@gmail.com

echo.
echo [3/8] Checking repository status...
git status

echo.
echo [4/8] Adding all files to staging...
git add .
if %errorlevel% neq 0 (
    echo ERROR: Failed to add files!
    pause
    exit /b 1
)

echo.
echo [5/8] Creating initial commit...
git commit -m "Initial commit: Smart PMPML v3.0 with 3-panel system, registration, and autocomplete"
if %errorlevel% neq 0 (
    echo ERROR: Commit failed!
    pause
    exit /b 1
)

echo.
echo [6/8] Renaming branch to 'main'...
git branch -M main

echo.
echo [7/8] Adding remote repository...
git remote remove origin 2>nul
git remote add origin https://github.com/oshanmitkari/SMART_PMPML_WEBSITE.git
if %errorlevel% neq 0 (
    echo ERROR: Failed to add remote!
    pause
    exit /b 1
)

echo.
echo [8/8] Pushing to GitHub...
echo.
echo IMPORTANT: When prompted for password, use your Personal Access Token!
echo (Not your GitHub password)
echo.
echo To create a token:
echo 1. Go to GitHub Settings ^> Developer settings ^> Personal access tokens
echo 2. Generate new token (classic)
echo 3. Select 'repo' scope
echo 4. Copy and paste the token when prompted
echo.
pause

git push -u origin main
if %errorlevel% neq 0 (
    echo.
    echo ERROR: Push failed!
    echo.
    echo Common solutions:
    echo - Make sure you're using a Personal Access Token, not your password
    echo - Check your internet connection
    echo - Verify the repository exists on GitHub
    echo.
    pause
    exit /b 1
)

echo.
echo ========================================
echo SUCCESS! Your code is now on GitHub!
echo ========================================
echo.
echo Visit your repository at:
echo https://github.com/oshanmitkari/SMART_PMPML_WEBSITE
echo.
pause

