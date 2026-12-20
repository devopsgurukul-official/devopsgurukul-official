# Changes, tags and GitHub Releases

Use this pull-request flow:

```text
feature/<name> -> develop -> main -> release-X.Y.Z tag / GitHub Release
```

- `develop` is the default branch. Feature PRs must originate from `feature/*`.
- Only same-repository `develop` may be merged into `main`.
- Publish a GitHub Release with a `release-X.Y.Z` tag **from `main`**, for example `release-1.0.0`. Do not create release branches.
- In **Releases -> Draft a new release**, explicitly select **Target: main**; the repository's default branch remains `develop`.
- The published-release workflow validates the tag format, the `main` target, the exact tag commit, and its membership in `main`, then runs the statistics tests.
- `main` and `develop` require PRs, resolved conversations and successful branch-policy checks. They cannot be deleted or force-pushed. Reviewer approval is not required for this single-maintainer repository.
- `release-*` tags cannot be moved or deleted. Use a new version for each release.
- Incorrectly named PRs can be opened, but the required branch-policy check rejects them.
- Creating or pushing tags/branches, merging PRs, draft releases and prereleases do not run production release jobs. Publish a stable GitHub Release to run the pipeline.

After the `develop` -> `main` PR has been merged:

```sh
gh release create release-1.0.1 --target main --title "release-1.0.1" --generate-notes
```

The repository Actions policy explicitly permits `pull_request_target` and `workflow_dispatch` only for `.github/workflows/branch-policy.yml`. This trusted workflow reads PR metadata without checking out PR code; other workflows retain GitHub's default event restrictions.

GitHub displays the profile README from the default branch (`develop`). It has no separate production deployment gate, so merging a README change into `develop` makes it public immediately. The website deploys only when a stable GitHub Release is published with a versioned tag from `main`.

## Statistics automation

The daily/manual statistics workflow tests the updater and proposes a `feature/profile-stats-*` PR into `develop`. It never pushes to a protected branch and never publishes a release.

Merge or close an existing statistics PR before another update is proposed. Merge the PR to publish its counts. The bot explicitly dispatches the branch-policy workflow for its PR because events from `GITHUB_TOKEN` do not reliably trigger another workflow.

Run the updater tests locally with:

```sh
python3 -B -m unittest discover -s .github/scripts -p 'test_*.py'
```
