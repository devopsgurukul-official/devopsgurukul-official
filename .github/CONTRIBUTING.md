# Changes and release branches

Use this pull-request flow:

```text
feature/<name> -> develop -> release-X.Y.Z -> main
```

- `develop` is the default branch. Feature PRs must originate from `feature/*`.
- Create `release-X.Y.Z` from a reviewed commit in `develop`, for example `release-1.0.0`. Creating the branch runs release validation against that exact commit.
- Only same-repository `develop` may open promotion PRs into release branches. Only same-repository versioned release branches may be merged into `main`.
- `main`, `develop` and `release-*` require PRs, resolved conversations and successful branch-policy checks. They cannot be deleted or force-pushed. Reviewer approval is not required for this single-maintainer repository.
- Incorrectly named PRs can be opened, but the required branch-policy check rejects them.
- Creating tags or other branches, updating existing release branches, and merging into `main` or `develop` do not run release jobs. GitHub can list non-release branch/tag creation events as skipped runs.
- Releases are branches, not GitHub Release objects or tags.

GitHub displays the profile README from the default branch (`develop`). It has no separate production deployment gate, so merging a README change into `develop` makes it public immediately. The website has a separate production pipeline that deploys only when a versioned release branch is created.

## Statistics automation

The daily/manual statistics workflow tests the updater and proposes a `feature/profile-stats-*` PR into `develop`. It never pushes to a protected branch and never publishes a release.

Merge or close an existing statistics PR before another update is proposed. Merge the PR to publish its counts. The bot explicitly dispatches the branch-policy workflow for its PR because events from `GITHUB_TOKEN` do not reliably trigger another workflow.

Run the updater tests locally with:

```sh
python3 -B -m unittest discover -s .github/scripts -p 'test_*.py'
```
