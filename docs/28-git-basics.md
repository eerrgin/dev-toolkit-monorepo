# Git Basics for Learners

Git records changes over time. A commit should represent one understandable step, not an arbitrary number of files.

```bash
git status
git add path/to/file.py
git commit -m "feat: add temperature converter"
git log --oneline -5
```

Use branches for experiments and pull requests for review. Before committing, inspect `git diff` and make sure no secrets or generated files are included. Commit messages should describe the change accurately; do not manufacture commits to inflate activity.
