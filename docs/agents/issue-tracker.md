# Issue tracker: GitHub

Issues and specs for `itkzj/solid-color-reticle` live as GitHub issues. Use the `gh` CLI for tracker operations.

## Conventions

- **Create an issue** with `gh issue create --title "..." --body "..."`. Pass a file with `--body-file` for multi-line bodies.
- **Read an issue** with `gh issue view <number> --json number,title,body,labels,comments`.
- **List issues** with `gh issue list --state open --json number,title,body,labels,comments`. Use `--label` and `--state` filters as needed.
- **Add a sub-issue** with `gh issue create --parent <parent> ...` or `gh issue edit <parent> --add-sub-issue <child>` (`gh` 2.94+). With an older CLI, use `gh api --method POST repos/<owner>/<repo>/issues/<parent>/sub_issues -F sub_issue_id=<child-db-id>`. Where native sub-issues are unavailable, put `Part of #<parent>` at the top of the child body.
- **Add a dependency** with `gh issue create --blocked-by <n>,<n> ...` or `gh issue edit <child> --add-blocked-by <blocker>` (`gh` 2.94+). With an older CLI, use `gh api --method POST repos/<owner>/<repo>/issues/<child>/dependencies/blocked_by -F issue_id=<blocker-db-id>`. Read the numeric database ID for either API with `gh api repos/<owner>/<repo>/issues/<n> --jq .id`. Where native dependencies are unavailable, use a `Blocked by: #<n>, #<n>` line at the top of the child body.
- **Count open blockers** with `gh api repos/<owner>/<repo>/issues/<n> --jq .issue_dependencies_summary.blocked_by`. For `gh issue view <n> --json blockedBy`, filter with `--jq '[.blockedBy.nodes[] | select(.state == "OPEN")] | length'`. A ticket is unblocked when every blocker is closed.
- **Comment** with `gh issue comment <number> --body "..."`.
- **Apply or remove a label** with `gh issue edit <number> --add-label "..."` or `--remove-label "..."`. Apply labels according to the skill running the workflow.
- **Close an issue** by posting the explanation with `gh issue comment <number> --body "..."` and then running `gh issue close <number>`.

Check the target with `gh repo view --json nameWithOwner` before the first issue write in a session. Use `--repo itkzj/solid-color-reticle` if the CLI resolves another repository.

## Pull requests as a triage surface

**PRs as a request surface: no.** _(Set to `yes` if this repo treats external PRs as feature requests. `/triage` reads this flag.)_

When set to `yes`, triage external PRs using the same labels and states as issues. Read them with `gh pr view <number>`, `gh pr view <number> --comments`, and `gh pr diff <number>`. Use `gh pr comment`, `gh pr edit`, and `gh pr close` for updates. GitHub shares one number space across issues and PRs. Resolve an ambiguous number with `gh pr view <number>` and fall back to `gh issue view <number>`.

## When a skill says “publish to the issue tracker”

Create a GitHub issue.

## When a skill says “fetch the relevant ticket”

Read the GitHub issue as described in Conventions.

## Wayfinding operations

- **Map** uses `wayfinder:map` and holds the Notes, Decisions so far, and Fog sections.
- **Child ticket** uses the type selected by `/wayfinder` from `wayfinder:research`, `wayfinder:prototype`, `wayfinder:grilling`, and `wayfinder:task`. Link it as a GitHub sub-issue. Where native sub-issues are unavailable, add it to the map's task list and put `Part of #<map>` at the top of the child body.
- **Frontier** consists of open children with no assignee and all blockers closed. Take the first eligible ticket in map order.
- **Claim** with `gh issue edit <n> --add-assignee @me`.
- **Resolve** by commenting with the answer, closing the child, and adding a short decision and link to the map's Decisions so far.
