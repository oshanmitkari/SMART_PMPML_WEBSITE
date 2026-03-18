# 🚀 Git Setup Guide - Smart PMPML

This guide will help you upload your Smart PMPML project to GitHub.

**Repository URL:** https://github.com/oshanmitkari/SMART_PMPML_WEBSITE

---

## 📋 Prerequisites

Before you begin, make sure you have:

- ✅ Git installed on your computer
- ✅ GitHub account created
- ✅ Repository created at: https://github.com/oshanmitkari/SMART_PMPML_WEBSITE
- ✅ All project files ready

---

## 🔧 Step-by-Step Instructions

### Step 1: Open Terminal/Command Prompt

Navigate to your project directory:

```bash
cd C:\Users\oshan\Desktop\smart-pmpml-v3\smart-pmpml-bus-app
```

---

### Step 2: Initialize Git Repository (if not already done)

```bash
git init
```

**Expected output:**
```
Initialized empty Git repository in C:/Users/oshan/Desktop/smart-pmpml-v3/smart-pmpml-bus-app/.git/
```

---

### Step 3: Configure Git (First Time Only)

Set your name and email:

```bash
git config --global user.name "Oshan Mitkari"
git config --global user.email "your-email@example.com"
```

Replace `your-email@example.com` with your actual GitHub email.

---

### Step 4: Check Git Status

See which files will be added:

```bash
git status
```

This shows all untracked files. The `.gitignore` file will automatically exclude:
- `__pycache__/` folders
- `*.pyc` files
- `venv/` virtual environment
- `frontend/static/uploads/*` uploaded images
- Other temporary files

---

### Step 5: Add All Files

Add all files to staging area:

```bash
git add .
```

**Or add specific files:**
```bash
git add README.md
git add backend/
git add frontend/
git add *.md
```

---

### Step 6: Verify What Will Be Committed

```bash
git status
```

You should see files in green (staged for commit).

---

### Step 7: Create Initial Commit

```bash
git commit -m "Initial commit: Smart PMPML v3.0 with 3-panel system, registration, and autocomplete"
```

**Expected output:**
```
[main (root-commit) abc1234] Initial commit: Smart PMPML v3.0...
 XX files changed, XXXX insertions(+)
 create mode 100644 README.md
 create mode 100644 backend/app.py
 ...
```

---

### Step 8: Rename Branch to 'main' (if needed)

GitHub uses 'main' as the default branch:

```bash
git branch -M main
```

---

### Step 9: Add Remote Repository

Connect your local repository to GitHub:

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

### Step 10: Push to GitHub

Push your code to GitHub:

```bash
git push -u origin main
```

**If you get an authentication prompt:**
- Enter your GitHub username
- For password, use a **Personal Access Token** (not your GitHub password)

**To create a Personal Access Token:**
1. Go to GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic)
2. Click "Generate new token (classic)"
3. Select scopes: `repo` (full control of private repositories)
4. Copy the token and use it as your password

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

## ✅ Verification

After pushing, verify your code is on GitHub:

1. Go to: https://github.com/oshanmitkari/SMART_PMPML_WEBSITE
2. You should see all your files
3. README.md should be displayed on the main page

---

## 🔄 Making Future Changes

After making changes to your code:

```bash
# 1. Check what changed
git status

# 2. Add changed files
git add .

# 3. Commit with a message
git commit -m "Add new feature: XYZ"

# 4. Push to GitHub
git push
```

---

## 📸 Adding Screenshots

After taking screenshots:

```bash
# 1. Add screenshots to the screenshots/ folder
# 2. Add them to git
git add screenshots/

# 3. Commit
git commit -m "Add application screenshots"

# 4. Push
git push
```

---

## 🆘 Common Issues & Solutions

### Issue 1: "fatal: remote origin already exists"

**Solution:**
```bash
git remote remove origin
git remote add origin https://github.com/oshanmitkari/SMART_PMPML_WEBSITE.git
```

### Issue 2: "Updates were rejected because the remote contains work"

**Solution (if you're sure you want to overwrite):**
```bash
git push -u origin main --force
```

⚠️ **Warning:** This will overwrite remote changes!

### Issue 3: Authentication Failed

**Solution:**
- Use a Personal Access Token instead of password
- Or use SSH keys (see GitHub documentation)

### Issue 4: Large files rejected

**Solution:**
- Make sure `.gitignore` is excluding large files
- Remove large files from git:
```bash
git rm --cached path/to/large/file
git commit -m "Remove large file"
```

---

## 📝 Quick Reference

```bash
# Initialize repository
git init

# Add files
git add .

# Commit changes
git commit -m "Your message"

# Add remote
git remote add origin https://github.com/oshanmitkari/SMART_PMPML_WEBSITE.git

# Push to GitHub
git push -u origin main

# Check status
git status

# View commit history
git log

# View remote URL
git remote -v
```

---

## 🎉 Success!

Your Smart PMPML project is now on GitHub! 🚀

**Next steps:**
1. Add screenshots to the `screenshots/` folder
2. Update README.md with actual screenshot images
3. Share your repository with others
4. Continue developing and pushing updates

---

**Need help?** Check the [Git documentation](https://git-scm.com/doc) or [GitHub guides](https://guides.github.com/)

