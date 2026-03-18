# 🚀 Git Push Commands - Smart PMPML

**Repository:** https://github.com/oshanmitkari/SMART_PMPML_WEBSITE  
**Email:** oshanmitkari778@gmail.com  
**Username:** Oshan Mitkari

---

## ✅ PRE-PUSH VERIFICATION

Your `.gitignore` is properly configured to exclude:
- ✅ `__pycache__/` and `*.pyc` files
- ✅ `venv/`, `env/`, `ENV/` virtual environments
- ✅ `frontend/static/uploads/*` uploaded images
- ✅ `.idea/`, `.vscode/` IDE folders
- ✅ `.env` environment files
- ✅ `*.log`, `*.tmp`, `*.bak` temporary files

Files that WILL be included:
- ✅ All `.md` documentation files (README, LICENSE, CONTRIBUTING, etc.)
- ✅ `backend/` folder (app.py, seed_db.py, create_users.py, requirements.txt)
- ✅ `frontend/` folder (all templates and static files)
- ✅ `screenshots/` folder structure

---

## 🔑 STEP 0: Create Personal Access Token (Do This First!)

Before running the commands, create a GitHub Personal Access Token:

1. Go to: https://github.com/settings/tokens
2. Click **"Generate new token (classic)"**
3. Give it a name: `Smart PMPML Push`
4. Select expiration: `90 days` or `No expiration`
5. Check the **`repo`** scope (full control of private repositories)
6. Click **"Generate token"**
7. **COPY THE TOKEN** - you won't see it again!
8. Save it somewhere safe (you'll need it in Step 6)

---

## 📋 STEP-BY-STEP COMMANDS

### STEP 1: Open Terminal

**Option A: PowerShell**
- Press `Win + X` → Select "Windows PowerShell" or "Terminal"

**Option B: Git Bash**
- Search for "Git Bash" in Start menu → Open it

---

### STEP 2: Navigate to Project Directory

Copy and paste this command:

```bash
cd C:\Users\oshan\Desktop\smart-pmpml-v3\smart-pmpml-bus-app
```

**Expected output:**
```
(You'll be in the project directory)
```

---

### STEP 3: Initialize Git Repository

```bash
git init
```

**Expected output:**
```
Initialized empty Git repository in C:/Users/oshan/Desktop/smart-pmpml-v3/smart-pmpml-bus-app/.git/
```

---

### STEP 4: Configure Git User Settings

```bash
git config --global user.name "Oshan Mitkari"
git config --global user.email "oshanmitkari778@gmail.com"
```

**Verify configuration:**
```bash
git config --global user.name
git config --global user.email
```

**Expected output:**
```
Oshan Mitkari
oshanmitkari778@gmail.com
```

---

### STEP 5: Add All Files to Staging

```bash
git add .
```

**Check what will be committed:**
```bash
git status
```

**Expected output:**
```
On branch master

No commits yet

Changes to be committed:
  (use "git rm --cached <file>..." to unstage)
        new file:   .gitignore
        new file:   3_PANELS_SUMMARY.md
        new file:   AUTOCOMPLETE_FEATURE.md
        new file:   CONTRIBUTING.md
        new file:   CREDENTIALS.md
        new file:   LICENSE
        new file:   README.md
        new file:   backend/app.py
        new file:   backend/requirements.txt
        ... (and many more files)
```

---

### STEP 6: Create Initial Commit

```bash
git commit -m "Initial commit: Smart PMPML v3.0 with 3-panel system, registration, and autocomplete"
```

**Expected output:**
```
[master (root-commit) abc1234] Initial commit: Smart PMPML v3.0...
 XX files changed, XXXX insertions(+)
 create mode 100644 .gitignore
 create mode 100644 README.md
 create mode 100644 backend/app.py
 ...
```

---

### STEP 7: Rename Branch to 'main'

```bash
git branch -M main
```

**No output expected (silent success)**

---

### STEP 8: Add Remote Repository

```bash
git remote add origin https://github.com/oshanmitkari/SMART_PMPML_WEBSITE.git
```

**Verify remote was added:**
```bash
git remote -v
```

**Expected output:**
```
origin  https://github.com/oshanmitkari/SMART_PMPML_WEBSITE.git (fetch)
origin  https://github.com/oshanmitkari/SMART_PMPML_WEBSITE.git (push)
```

---

### STEP 9: Push to GitHub

```bash
git push -u origin main
```

**⚠️ IMPORTANT: Authentication Prompt**

You will be prompted for credentials:

```
Username for 'https://github.com': oshanmitkari
Password for 'https://oshanmitkari@github.com':
```

**For Username:** Type `oshanmitkari` and press Enter

**For Password:** 
- **DO NOT** type your GitHub password!
- **PASTE** the Personal Access Token you created in Step 0
- Press Enter

**Expected output:**
```
Enumerating objects: XX, done.
Counting objects: 100% (XX/XX), done.
Delta compression using up to X threads
Compressing objects: 100% (XX/XX), done.
Writing objects: 100% (XX/XX), XX.XX KiB | XX.XX MiB/s, done.
Total XX (delta X), reused 0 (delta 0), pack-reused 0
To https://github.com/oshanmitkari/SMART_PMPML_WEBSITE.git
 * [new branch]      main -> main
Branch 'main' set up to track remote branch 'main' from 'origin'.
```

---

## ✅ STEP 10: Verify on GitHub

1. Open your browser
2. Go to: https://github.com/oshanmitkari/SMART_PMPML_WEBSITE
3. You should see:
   - ✅ All your files
   - ✅ README.md displayed on the main page
   - ✅ Commit message: "Initial commit: Smart PMPML v3.0..."
   - ✅ All documentation files

---

## 🎉 SUCCESS!

Your Smart PMPML project is now live on GitHub! 🚀

**Repository URL:** https://github.com/oshanmitkari/SMART_PMPML_WEBSITE

---

## 📸 OPTIONAL: Add Screenshots Later

After taking screenshots:

```bash
git add screenshots/
git commit -m "Add application screenshots"
git push
```

---

## 🔄 FUTURE UPDATES

When you make changes to your code:

```bash
# Check what changed
git status

# Add changed files
git add .

# Commit with a message
git commit -m "Description of changes"

# Push to GitHub
git push
```

---

## ❌ TROUBLESHOOTING

### Issue: "fatal: remote origin already exists"
```bash
git remote remove origin
git remote add origin https://github.com/oshanmitkari/SMART_PMPML_WEBSITE.git
```

### Issue: "Authentication failed"
- Make sure you're using the Personal Access Token, not your password
- Regenerate token if it expired

### Issue: "Updates were rejected"
```bash
git pull origin main --rebase
git push -u origin main
```

---

**Need help? Check GIT_SETUP_GUIDE.md for more details!**

