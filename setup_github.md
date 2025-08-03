# Setting up GitHub Repository "gd"

## Steps to create the GitHub repository:

### 1. Create the repository on GitHub:
1. Go to https://github.com
2. Click the "+" icon in the top right corner
3. Select "New repository"
4. Repository name: `gd`
5. Description: `Geometry Dash games built with Python turtle graphics`
6. Make it **Public**
7. **DO NOT** initialize with README, .gitignore, or license (we already have these)
8. Click "Create repository"

### 2. Connect your local repository to GitHub:
After creating the repository, GitHub will show you commands. Use these:

```bash
# Add the remote repository
git remote add origin https://github.com/YOUR_USERNAME/gd.git

# Push your code to GitHub
git branch -M main
git push -u origin main
```

### 3. Replace YOUR_USERNAME with your actual GitHub username in the commands above.

## Repository Contents:
- `geometry_dash.py` - Basic Geometry Dash game
- `geometry_dash_advanced.py` - Advanced version with power-ups and particles
- `main.py` - Basic Python examples
- `README.md` - Project documentation
- `requirements.txt` - Python dependencies
- `.gitignore` - Git ignore file for Python projects

## Features:
- Two complete Geometry Dash games
- Particle effects and power-ups
- High score tracking
- Parallax backgrounds
- Multiple obstacle types
- Smooth 60 FPS gameplay 