#!/usr/bin/env bash
# Auto-sync script for Claude Code sessions
# This eliminates manual PR creation by syncing main to the Claude feature branch

set -e

BRANCH_NAME="claude/analytics-implementation-011CUthMP1wU6aBE5wrCSmnf"
CURRENT_BRANCH=$(git branch --show-current)

echo "🔄 Starting auto-sync to $BRANCH_NAME..."

# If we're not on main, switch to it
if [ "$CURRENT_BRANCH" != "main" ]; then
    echo "📍 Switching to main branch..."
    git checkout main
fi

# Check if there are uncommitted changes
if ! git diff-index --quiet HEAD --; then
    echo "💾 Uncommitted changes detected on main"
    STASHED=true
    git stash push -m "Auto-stash before sync"
else
    STASHED=false
fi

# Switch to feature branch (create if doesn't exist)
echo "📍 Switching to feature branch..."
if git show-ref --verify --quiet refs/heads/$BRANCH_NAME; then
    git checkout $BRANCH_NAME
else
    git checkout -b $BRANCH_NAME
fi

# Merge main into feature branch
echo "🔀 Merging main into feature branch..."
git merge main --no-edit -m "Sync main to Claude feature branch"

# Push to remote
echo "⬆️  Pushing to remote..."
git push -u origin $BRANCH_NAME

# Switch back to main
echo "📍 Switching back to main..."
git checkout main

# Restore stashed changes if any
if [ "$STASHED" = true ]; then
    echo "♻️  Restoring stashed changes..."
    git stash pop
fi

echo "✅ Sync complete! Feature branch is up to date with main."
echo "🌐 You can now merge via: https://github.com/shadowdevnotreal/CyberSecToolkit/compare/$BRANCH_NAME"
