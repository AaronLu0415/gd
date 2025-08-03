@echo off
echo Setting up GitHub repository for Geometry Dash games...
echo.

echo Please enter your GitHub username:
set /p username=

echo.
echo Adding remote repository...
git remote add origin https://github.com/%username%/gd.git

echo.
echo Renaming branch to main...
git branch -M main

echo.
echo Pushing to GitHub...
git push -u origin main

echo.
echo Done! Your Geometry Dash games are now on GitHub at:
echo https://github.com/%username%/gd
echo.
pause 