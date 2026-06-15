# Git & GitHub - Installation Guide

## What is Git? What is GitHub?

- **Git** is a version control system that tracks changes in your code
- **GitHub** is an online platform that hosts Git repositories, making it easy to share and collaborate on code

During the workshop, we will use GitHub to share code and materials with you.

---

## Step 1: Create a GitHub Account

If you don't already have one:

1. Go to [https://github.com](https://github.com)
2. Click **Sign up** and follow the steps to create a free account
3. Verify your email address

---

## Step 2: Install Git

### macOS

Git is often pre-installed. Check by opening **Terminal** and running:

```bash
git --version
```

If Git is not installed, you will be prompted to install the **Xcode Command Line Tools**. Accept the prompt and follow the instructions. Alternatively:

```bash
xcode-select --install
```

### Windows

1. Download Git from [https://git-scm.com/download/win](https://git-scm.com/download/win)
2. Run the installer with the default settings
   - **Important:** When asked about "Adjusting your PATH", select **"Git from the command line and also from 3rd-party software"**
3. Complete the installation

### Linux (Ubuntu/Debian)

```bash
sudo apt-get update
sudo apt-get install git
```

---

## Step 3: Configure Git

Open a terminal (or Git Bash on Windows) and set your identity:

```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

Use the same email address you used for your GitHub account.

---

## Step 4: Clone a Repository (Test Your Setup)

To verify everything works, try cloning a public repository:

```bash
cd ~/Desktop
git clone https://github.com/octocat/Hello-World.git
```

If successful, you should see a new `Hello-World` folder on your Desktop.

You can delete it afterwards:

```bash
rm -rf ~/Desktop/Hello-World
```

---

## Key Git Commands (Quick Reference)

| Command | What it does |
|---|---|
| `git clone <url>` | Download a repository from GitHub |
| `git pull` | Update your local copy with the latest changes |
| `git status` | See what files have changed |
| `git add .` | Stage all changes for commit |
| `git commit -m "message"` | Save staged changes with a description |
| `git push` | Upload your commits to GitHub |

---

## Using Git in VS Code

VS Code has built-in Git support:

1. Open a folder that is a Git repository
2. Click the **Source Control** icon in the left sidebar (branch icon)
3. You can stage, commit, pull, and push directly from the VS Code interface

---

## Troubleshooting

| Problem | Solution |
|---|---|
| `git: command not found` | Make sure Git is installed and restart your terminal |
| Authentication errors when pushing | GitHub now requires a personal access token or SSH key instead of a password. See [GitHub's guide on authentication](https://docs.github.com/en/authentication) |
| Permission denied (publickey) | You need to set up an SSH key. See [GitHub SSH setup guide](https://docs.github.com/en/authentication/connecting-to-github-with-ssh) |

If you run into any issues, please contact us before the workshop so we can help you get set up.
