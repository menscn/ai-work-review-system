# Git Setup And Audit

Use Git as an audit trail, not as a silent automation target.

Git setup can be offered during bootstrap, but daily Git decisions belong to the runtime workspace rules after handoff.

## Dependency Check

Check:

- Git executable exists.
- `user.name` is configured.
- `user.email` is configured.
- default branch is `main`.
- target workspace is or is not a Git repository.

If Git is missing, request confirmation before installing.

Suggested installers:

- Windows: `winget install --id Git.Git -e`
- macOS: `xcode-select --install` or `brew install git`
- Linux: use the distribution package manager.

## Initialize

After confirmation:

```text
git init
git branch -M main
python <skill-dir>/scripts/git_snapshot.py <workspace> --commit-message "init: create AI work review system" --yes-i-have-user-approval
```

Ask before committing.

## Large Files

If source files are large, do not blindly commit them. Offer:

- Use Git LFS.
- Register external path under `40_外部资料/`.
- Keep in `00_收件箱/` until reviewed.

## Daily Commits

Recommended commit after approved review:

```text
review: close workday YYYY-MM-DD
```

The helper script excludes `00_收件箱/` by default so pending or unreviewed material is not silently committed. Use `--include-inbox` only after the user confirms those files are reviewed and safe to include.
