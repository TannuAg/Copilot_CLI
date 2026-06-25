# GitHub Spec Kit Setup Guide

## Overview
Spec Kit is an open source toolkit that enables **Spec-Driven Development** - focusing on product scenarios and predictable outcomes instead of "vibe coding."

**Official Repository:** https://github.com/github/spec-kit

---

## Prerequisites

Before setting up, ensure you have the following installed:

- **Python 3.11+** - `python3 --version`
- **Git** - `git --version`
- **uv** (Python package manager) - [Installation](https://docs.astral.sh/uv/)
- **AI Coding Agent** - GitHub Copilot, Claude Code, Codebuddy CLI, Gemini CLI, or Pi Coding Agent

### Install uv (if not already installed)

```bash
# Download and install uv
curl -LsSf https://astral.sh/uv/install.sh | sh

# Add to PATH
export PATH="/home/codespace/.local/bin:$PATH"

# Verify installation
uv --version
```

---

## Installation & Setup Steps

### Step 1: Get the Latest Release Version

```bash
curl -s https://api.github.com/repos/github/spec-kit/releases/latest | grep '"tag_name"' | head -1
```

**Current Version:** v0.11.6

### Step 2: Install Specify CLI

```bash
export PATH="/home/codespace/.local/bin:$PATH"

uv tool install specify-cli --from git+https://github.com/github/spec-kit.git@v0.11.6
```

**What this installs:**
- `specify` CLI tool
- Required dependencies (15 packages total)
- Integration support for various AI agents

### Step 3: Verify Installation

```bash
specify version
```

**Expected Output:**
- CLI Version: 0.11.6
- Python: 3.12.1
- Platform: Linux/macOS/Windows

### Step 4: Initialize a Project

Choose your integration agent (copilot, claude, gemini, codebuddy, or pi):

```bash
# Navigate to where you want the project
cd /workspaces

# Initialize the project
specify init my-project --integration copilot
```

**Generated Structure:**
```
my-project/
├── .specify/          # Specification templates and scripts
├── .github/           # GitHub configuration
├── .vscode/           # VS Code settings
└── .gitignore         # Git ignore patterns
```

### Step 5: Verify Project Setup

```bash
cd my-project
ls -la
```

---

## Running Spec Kit Ceremonies

### Available Commands in Your Coding Agent

Once initialized, use these slash commands in your AI coding agent (e.g., GitHub Copilot in VS Code):

#### Core Ceremonies (Required)

1. **Establish Principles**
   ```
   /speckit.constitution Create principles focused on code quality, testing standards, user experience consistency, and performance requirements
   ```
   - Defines project governance and development guidelines

2. **Create Specification**
   ```
   /speckit.specify Build an application that organizes photos in albums grouped by date with drag-and-drop reorganization
   ```
   - Describe what you want to build (focus on WHAT and WHY, not HOW)

3. **Generate Implementation Plan**
   ```
   /speckit.plan Create a technical implementation plan
   ```
   - Breaks down the specification into architecture and technical approach

4. **Create Action Items**
   ```
   /speckit.tasks Generate actionable tasks from the implementation plan
   ```
   - Breaks down into specific, implementable tasks

5. **Execute Implementation**
   ```
   /speckit.implement Execute the implementation based on tasks
   ```
   - AI agent implements based on the spec

6. **Converge & Assess**
   ```
   /speckit.converge Assess the codebase and append remaining work as tasks
   ```
   - Final assessment and remaining work

#### Optional Enhancement Commands

- **`/speckit.clarify`** - Ask structured questions to de-risk ambiguous areas (run before `/speckit.plan`)
- **`/speckit.analyze`** - Cross-artifact consistency & alignment report (after `/speckit.tasks`)
- **`/speckit.checklist`** - Generate quality checklists (after `/speckit.plan`)

---

## Command-Line Reference

### Version & Checking for Updates

```bash
# Check current version
specify version

# Check if newer version available (read-only, no changes)
specify self check

# Preview upgrade without applying
specify self upgrade --dry-run

# Upgrade to latest version
specify self upgrade

# Upgrade to specific version
specify self upgrade --tag v0.12.0
```

### Other Useful Commands

```bash
# View help
specify --help

# Initialize with specific script type (sh or ps)
specify init project-name --integration copilot --script sh
```

---

## Project Structure After Initialization

```
.specify/
├── scripts/
│   ├── bash/          # Bash scripts (.sh files)
│   └── powershell/    # PowerShell scripts (.ps1 files)
├── templates/         # Spec templates and examples
└── extensions/        # Bundled extensions

.github/
├── agent-context/     # Agent context configuration
└── workflows/         # CI/CD workflows (if set up)

.vscode/
└── settings.json      # VS Code configuration for the project
```

---

## Important Notes

### Security

After initialization, some agents may store credentials in the `.github/` folder. Consider adding sensitive paths to `.gitignore`:

```bash
echo ".github/agent-context/" >> .gitignore
```

### Official Package

⚠️ **Important:** The only official Spec Kit packages come from the GitHub repository. Any packages on PyPI with the same name are **not** affiliated with this project and are not maintained by the Spec Kit team.

### Git Integration

Git is optional but recommended, especially for the git extension. If you plan to use git features, ensure Git is initialized:

```bash
cd my-project
git init
git add .
git commit -m "Initial spec-kit project setup"
```

---

## Troubleshooting

### Command Not Found: specify

**Issue:** `command not found: specify`

**Solution:** Add uv to your PATH:
```bash
export PATH="/home/codespace/.local/bin:$PATH"
```

To make it permanent, add to your shell profile:
```bash
# For bash (~/.bashrc or ~/.bash_profile)
echo 'export PATH="/home/codespace/.local/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
```

### uv Not Installed

**Issue:** `command not found: uv`

**Solution:** Install uv first
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### Permission Denied on Scripts

**Solution:** Make scripts executable
```bash
chmod +x .specify/scripts/bash/*.sh
chmod +x .specify/scripts/powershell/*.ps1
```

---

## Workflow Example

Here's a typical spec-kit workflow:

```bash
# 1. Create project
specify init photo-album-app --integration copilot
cd photo-album-app

# 2. In your AI agent (GitHub Copilot in VS Code):
# /speckit.constitution Create principles for code quality and UX

# /speckit.specify Build an app that organizes photos in albums by date

# /speckit.plan Create technical implementation plan

# /speckit.tasks Generate actionable tasks

# /speckit.implement Execute implementation

# /speckit.converge Assess and finalize remaining work

# 3. Back in terminal:
git add .
git commit -m "Photo album app - spec-kit implementation"
```

---

## Resources

- **Official Documentation:** https://github.github.io/spec-kit/
- **GitHub Repository:** https://github.com/github/spec-kit
- **Installation Guide:** https://github.com/github/spec-kit/blob/main/docs/installation.md
- **Upgrade Guide:** https://github.com/github/spec-kit/blob/main/docs/upgrade.md
- **uv Package Manager:** https://docs.astral.sh/uv/

---

## Quick Reference Commands

```bash
# Setup
export PATH="/home/codespace/.local/bin:$PATH"
uv tool install specify-cli --from git+https://github.com/github/spec-kit.git@v0.11.6
specify version

# Project Management
specify init my-project --integration copilot
cd my-project

# Maintenance
specify self check          # Check for updates
specify self upgrade        # Upgrade to latest
specify self upgrade --dry-run  # Preview upgrade
```

---

**Last Updated:** June 24, 2026  
**Setup Date:** June 24, 2026  
**Spec Kit Version:** v0.11.6  
**Platform:** Linux (Ubuntu 24.04.4 LTS)
