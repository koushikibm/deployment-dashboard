# 🚀 GitHub Deployment Guide

This guide will help you deploy the Deployment Dashboard mockup to GitHub.

## 📋 Pre-Deployment Checklist

- [ ] Review and update `.gitignore` to exclude sensitive files
- [ ] Remove any hardcoded credentials or API keys from code
- [ ] Ensure `.env` file is in `.gitignore` (never commit secrets!)
- [ ] Test the demo version locally
- [ ] Review all files before committing

---

## 🎯 Deployment Options

### Option 1: GitHub Pages (Static Dashboard) ⭐ Recommended for Mockup

Perfect for showcasing the **DEMO version** of the dashboard. This is free and requires no backend.

#### Steps:

1. **Prepare the Repository**
   ```bash
   # Navigate to your project directory
   cd Deployment-dashboard-2nd-mockup
   
   # Initialize git if not already done
   git init
   
   # Add all files (respects .gitignore)
   git add .
   
   # Commit
   git commit -m "Initial commit: Deployment Dashboard mockup"
   ```

2. **Create GitHub Repository**
   - Go to https://github.com/new
   - Repository name: `deployment-dashboard` (or your preferred name)
   - Description: "Unified Deployment Tracking Dashboard for IBM Trusteer"
   - Choose **Public** (for GitHub Pages) or **Private** (if internal only)
   - **DO NOT** initialize with README, .gitignore, or license (you already have these)
   - Click "Create repository"

3. **Push to GitHub**
   ```bash
   # Add remote (replace YOUR_USERNAME with your GitHub username)
   git remote add origin https://github.com/YOUR_USERNAME/deployment-dashboard.git
   
   # Rename branch to main (if needed)
   git branch -M main
   
   # Push to GitHub
   git push -u origin main
   ```

4. **Enable GitHub Pages**
   - Go to your repository on GitHub
   - Click **Settings** → **Pages** (left sidebar)
   - Under "Source", select:
     - **Branch**: `main`
     - **Folder**: `/ (root)` or `/Deployment-dashboard-2nd-mockup`
   - Click **Save**
   - Your site will be available at: `https://YOUR_USERNAME.github.io/deployment-dashboard/`

5. **Configure for GitHub Pages**
   
   Since GitHub Pages serves from the root, you have two options:

   **Option A: Move dashboard-DEMO.html to index.html**
   ```bash
   cp dashboard-DEMO.html index.html
   git add index.html
   git commit -m "Add index.html for GitHub Pages"
   git push
   ```

   **Option B: Use a custom 404.html redirect**
   Create a simple `index.html` that redirects:
   ```html
   <!DOCTYPE html>
   <html>
   <head>
       <meta http-equiv="refresh" content="0; url=dashboard-DEMO.html">
   </head>
   <body></body>
   </html>
   ```

---

### Option 2: GitHub Repository Only (Code Hosting)

If you just want to host the code without a live demo:

1. Follow steps 1-3 from Option 1
2. Skip GitHub Pages setup
3. Users can clone and run locally

---

### Option 3: Backend Deployment (Production)

For the full-stack application with backend API:

#### Using GitHub Actions + Cloud Hosting

1. **Create GitHub Actions Workflow** (see `.github/workflows/deploy.yml`)

2. **Deploy Backend to:**
   - **Heroku** (free tier available)
   - **Railway** (free tier)
   - **Render** (free tier)
   - **IBM Cloud** (for internal use)

3. **Update Frontend API URL**
   - In `dashboard-PRODUCTION.html`, update `API_BASE_URL` to your deployed backend URL

---

## 🔒 Security Best Practices

### ✅ DO:
- ✅ Use `.gitignore` to exclude `.env` files
- ✅ Use GitHub Secrets for CI/CD credentials
- ✅ Never commit certificates (`.crt`, `.key` files)
- ✅ Use environment variables for all sensitive data
- ✅ Review files before committing

### ❌ DON'T:
- ❌ Commit `.env` files
- ❌ Commit API keys or tokens
- ❌ Commit certificates or private keys
- ❌ Hardcode credentials in source code
- ❌ Use `git add .` without reviewing

---

## 📁 Recommended Repository Structure

```
deployment-dashboard/
├── .gitignore
├── README.md
├── QUICK-START.md
├── DEPLOYMENT.md          # This file
├── requirements.txt
├── backend_api.py
├── dashboard-DEMO.html
├── dashboard-PRODUCTION.html
├── .env.example           # Template (safe to commit)
└── .github/
    └── workflows/
        └── deploy.yml     # CI/CD workflow (optional)
```

---

## 🎨 Customizing GitHub Pages

### Custom Domain (Optional)

1. Add a `CNAME` file to your repository root:
   ```
   deployments.yourdomain.com
   ```
2. Configure DNS settings with your domain provider
3. Update GitHub Pages settings to use custom domain

### Jekyll Configuration (Optional)

If you want to use Jekyll features, create `_config.yml`:
```yaml
theme: jekyll-theme-minimal
```

Or disable Jekyll by creating `.nojekyll` file:
```bash
touch .nojekyll
```

---

## 🔄 Updating the Deployment

After making changes:

```bash
# Make your changes
# ...

# Stage changes
git add .

# Commit
git commit -m "Description of changes"

# Push to GitHub
git push origin main
```

GitHub Pages will automatically rebuild (takes 1-2 minutes).

---

## 🧪 Testing Before Deployment

1. **Test locally:**
   ```bash
   # Test demo version
   open dashboard-DEMO.html
   
   # Test production version (requires backend)
   python backend_api.py
   open dashboard-PRODUCTION.html
   ```

2. **Verify .gitignore:**
   ```bash
   # Check what will be committed
   git status
   
   # Ensure .env is NOT listed
   ```

3. **Review sensitive data:**
   ```bash
   # Search for potential secrets
   grep -r "xoxb-" .  # Slack tokens
   grep -r "api_token" .  # API tokens
   grep -r "password" .  # Passwords
   ```

---

## 📊 GitHub Pages Limitations

- **Static files only** (no backend API)
- **HTTPS only** (good for security)
- **Public repos get free hosting**
- **Private repos require GitHub Pro** ($4/month) for Pages
- **Build time**: ~1-2 minutes after push

---

## 🆘 Troubleshooting

### Pages not updating?
- Wait 1-2 minutes after push
- Check GitHub Actions tab for build errors
- Clear browser cache (Ctrl+Shift+R / Cmd+Shift+R)

### 404 Error?
- Ensure `index.html` exists in root or selected folder
- Check Pages settings → Source folder matches your file location

### CORS Errors?
- GitHub Pages serves static files, so no CORS issues
- If connecting to external API, ensure API allows your domain

### Backend not accessible?
- GitHub Pages only serves static files
- Deploy backend separately (Heroku, Railway, etc.)
- Update frontend `API_BASE_URL` to backend URL

---

## 📚 Additional Resources

- [GitHub Pages Documentation](https://docs.github.com/en/pages)
- [GitHub Actions Documentation](https://docs.github.com/en/actions)
- [GitHub Secrets](https://docs.github.com/en/actions/security-guides/encrypted-secrets)

---

## ✅ Post-Deployment Checklist

- [ ] Verify GitHub Pages site is accessible
- [ ] Test all dashboard features
- [ ] Update README with live demo link
- [ ] Share repository link with team
- [ ] Set up branch protection (Settings → Branches)
- [ ] Add repository description and topics

---

## 📧 Support

For deployment issues:
- Check GitHub Pages status: https://www.githubstatus.com/
- Review repository Settings → Pages for errors
- Contact: Koushik Hathwar (koushik.hathwar@ibm.com)

---

**Last Updated**: 2024
**Version**: 1.0.0
