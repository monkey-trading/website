---
name: agent-code-review
description: Review a branch or GitHub PR against the team development checklist, with the current agent by default, or with independent Claude and Codex reviewers for each requested low, medium, or high review level. Writes local Markdown only; to post the findings on a GitHub PR, use agent-review-pr. Also says how any skill fixes an accepted finding — by class, not by instance — and when a PR's review loop ends.
---

# agent-code-review

Load on request for a local, single-agent, or multi-agent code review of the current branch or a
GitHub PR, before fixing an accepted finding, and to decide whether a PR's review loop has ended.
This skill creates local Markdown only: it never posts review comments or applies a
suggested fix. To draft the findings as comments on a GitHub PR, use
[agent-review-pr](../agent-review-pr/SKILL.md), which runs this skill.

## Files

Load in this order:

| File | When | Holds |
| --- | --- | --- |
| this file | every run, every fix of a finding | scope, review, final report, completion report, fixing an accepted finding, the review loop |
| [development-checklist](../../rules/development-checklist.md) | every run | everything a change must not miss |
| [references/severity.md](references/severity.md) | every run | how to grade a finding |
| [references/multi-agent.md](references/multi-agent.md) | multi-agent mode only | reviewer dispatch, cross-validation, consolidation |
| [templates/report.md](templates/report.md) | at completion | the user-facing report |

## Modes

- **Current-agent (default):** the agent running this skill reviews the scope and writes the final
  report. It sets both `Reported by` and `Validated by` to `Current agent` and dispatches no
  external agent.
- **Multi-agent:** independent Claude and Codex reviewers inspect the scope and cross-validate each
  other; the current agent writes the final context-aware assessment.

An explicit request for multi-agent review, or for a `low`, `medium`, or `high` review level,
selects multi-agent mode. A severity filter alone does not select a review level.

## Scope

- **Branch scope (default):** `git diff <base>...HEAD`; `<base>` defaults to `origin/main`.
- **PR scope:** an explicit PR number or URL. Save its metadata, diff, and file list once with
  read-only `gh` commands.

Honor a user-provided base ref, path subset, or commit range exactly. In PR scope, re-check the
head SHA immediately before the review begins. Use only read-only `gh` commands, and never print or
persist the GitHub credential. A caller such as `agent-review-pr` may hold a write-capable one, so
the no-post rule below is the safeguard.

Create the gitignored `agents/.processes/reviews/<YYYY-MM-DD-HHMM>-<kebab-slug>/` and save the
scope before any reviewer starts:

```bash
review_base_sha=$(git rev-parse <base>)
review_head_sha=$(git rev-parse HEAD)
review_args=("$review_base_sha...$review_head_sha")
# For an explicit range, set review_args=("$requested_range") instead.
# For a requested path subset, append with: review_args+=(-- "${requested_paths[@]}")
git diff "${review_args[@]}" > <run-dir>/.branch.diff
git diff --stat "${review_args[@]}" > <run-dir>/.branch.stat
git log --right-only --format='%B' "${review_args[0]}" > <run-dir>/.commits
```

When the branch has a PR, save its title and description as `<run-dir>/.pr.body` with
`gh pr view <branch> --json title,body --jq '.title + "\n\n" + .body'`, because the review grades their text
by plain-writing. When the PR does not exist yet, save the title and body drafted for it instead.

For PR scope:

```bash
gh pr view <pr> --json number,title,baseRefName,headRefName,headRefOid,headRepository \
  > <run-dir>/.pr.json
gh pr diff <pr> > <run-dir>/.pr.diff
gh pr diff <pr> --name-only > <run-dir>/.pr.files
gh pr view <pr> --json title,body --jq '.title + "\n\n" + .body' > <run-dir>/.pr.body
gh pr view <pr> --json commits --jq '.commits[] | .messageHeadline + "\n\n" + .messageBody' > <run-dir>/.commits
```

Record `scope.md`: scope type, mode, review levels, range and paths, base ref, resolved SHAs, the paths of the
diff, the stat, `.pr.body` and `.commits`, and the commands that created them. In branch scope, read
surrounding source from the recorded head SHA (`git show "$review_head_sha:<path>"`), not the live worktree.
In PR scope, read it from a local checkout at the recorded head SHA, and ask before fetching that SHA.

## Review

Read [AGENTS.md](../../AGENTS.md) and load every rule and implementation skill it selects for the
diff. Walk every applicable section of the development checklist in order, design first, and grade
each finding with the severity guide. In current-agent mode, re-check each accepted finding against
its source before writing the final report.

In either mode, the current agent also checks that each invariant in the fix notes of the branch
under review — in PR scope, the PR's head branch — holds across the diff
([Fixing an accepted finding](#fixing-an-accepted-finding)). A site where one fails is a finding,
unless the commits or the user show that the branch changed that invariant on purpose.

## Final report

Write `code-review-final.md` with accepted findings only, grouped under `## Critical`, `## High`,
`## Medium`, `## Low`, and `## Nit`, simplest complexity first in each group:

```markdown
### <Name — short imperative title>
- **Severity:** Critical | High | Medium | Low | Nit
- **Complexity:** Trivial | Small | Medium | Large
- **Confidence:** High | Medium | Low
- **Reported by:** Current agent | `<reviewer>`; list every reporting reviewer
- **Validated by:** Current agent | `<reviewer>: Confirmed | Rejected | Needs context`; list every validator
- **File(s):** `<path>:<line>` (or `<path>:<start>-<end>`)
- **Issue:** 1-3 complete sentences, by plain-writing.
- **Scenario:** the sequence of events that triggers it, or `n/a` for a style finding.
- **Suggested fix:** 1-3 complete sentences, by plain-writing.
```

## Completion report

Print [templates/report.md](templates/report.md) filled in. Replace every `{{…}}` so none remains,
keep every label and its order except where a rule below says otherwise, and fill it by these
rules:

- **Target:** `Branch <branch> vs <base>` or `PR #<number>`. **Title:** the PR title, or the
  branch's top commit subject. **Issues:** every GitHub issue in the branch name (`gh<n>`) or PR
  body (`#<n>`), or `no issue`.
- **Overview:** one or two sentences on what this review found, never on what the change does —
  `Why` and `What` cover that. It is the reason for the verdict: name the main problems and where
  they sit, or say that nothing blocks. Write `Two blocking problems in the replay demo: a
  hydration mismatch from reading the clock in render, and a tamper input with no accessible
  name.`, not `This PR adds tampering to the replay demo.` No restated finding text, no praise.
- **Why:** one or two sentences on the problem and the intended outcome, from the PR description or
  commits and the diff. Never invent intent.
- **What:** two to four bullets of behavior or data-flow changes, not files.
- **Fit to issue:** what the GitHub issue asks that the change covers, misses, or exceeds. Read it
  with `gh issue view <n> --comments`; say `no issue`, or `not checked — <reason>` when it cannot
  be read.
- **Risk:** one line — affected sections and components, static rendering, headers and CSP,
  privacy, public copy, owner actions at Vercel, rollback.
- **Tests:** one line — what the change's own tests cover and the notable gap.
- **Verdict:** `REQUEST CHANGES` when an accepted finding is Critical, High, or Medium, otherwise
  `APPROVE`, and nothing else; the `Overview` is its reason.
- **Findings:** one item per accepted finding, in `code-review-final.md` order, each field on its
  own sub-item. Keep `Reported by` and `Validated by` only in multi-agent mode. With no findings,
  the list is `none`.
- **Rejected:** multi-agent mode only — each candidate `consolidated.md` left rejected or needing
  context, with its reason. Drop the block in current-agent mode.
- **Range / Diff / Loaded:** the resolved range (or head SHA), the diff stat, and the rules and
  skills loaded.
- **Not verified:** what the review did not run or check — tests, the build, the browser check,
  Lighthouse, CI. `nothing` only when true.
- **Mode / Agents / Current agent:** `current-agent` or `multi-agent`; `Current agent only` or each
  review level and reviewer model; the provider, model, and effort writing the final assessment.
- **Final review:** the absolute path to `code-review-final.md`.

A calling skill that prints its own report built from these fields skips this one.

## Fixing an accepted finding

This skill never fixes code. Whoever fixes an accepted finding — in a self-review, in the review
loop before a PR is marked ready ([The review loop](#the-review-loop)), or when addressing PR
comments ([agent-address-pr-comments](../agent-address-pr-comments/SKILL.md)) —
fixes its class, not only the cited instance:

1. **Name the invariant** the finding breaks, in one checkable sentence: "every effect's cleanup
   undoes its setup", "a value that mirrors engine state is an integer with the engine's
   rounding", "every check runs against the build it means to judge".
2. **Fix every site.** Find every place in the PR's code, and in the code it touches, where that
   invariant can fail, and fix them all, not only the cited line. Check both directions and both
   sides wherever they apply: server and client render, success and error, mount and unmount,
   paused and running, narrow and wide viewports, a local build and a deployment.
3. **Test the class.** Add a test that covers the class, as a property or table test where one
   fits, not only the cited scenario, and mutation-check it as
   [development-checklist](../../rules/development-checklist.md#15-tests) requires. A finding no
   test can cover, such as wording, skips this step.
4. **Re-read the fix diff** before the next review round, against the finding's scenario and its
   neighbours, to check that the fix creates no mirror-image defect.
5. **Record the invariant and the sites fixed** in the branch's fix notes, under a heading for the
   round, so every later round checks the class instead of rediscovering it. An entry stays only
   while the branch means its invariant to hold: any change that alters a recorded invariant — a
   later fix, a revert, a rejected fix, or a change the user asks for — rewrites or removes the
   entry. The notes are the gitignored `agents/.processes/fixes/<branch>.md` in the main checkout,
   which every worktree finds with
   `dirname "$(git rev-parse --path-format=absolute --git-common-dir)"`, with the PR's head branch
   name kept whole (`fixes/0xjevons/replay-tamper-hint-gh12.md`). Only the agent that owns the PR
   branch writes them; a subagent returns its invariant and sites to that agent. A new branch
   starts with none ([git-workflow](../../rules/git-workflow.md#branches)).

Every round still reviews the full diff, except the re-check of a round's writing Mediums, which reviews only
the changed passages. The recorded invariants add to what a round checks and never narrow it.

## The review loop

A PR is marked ready through review rounds, numbered from the first on its branch. Each round runs this
skill in multi-agent mode at `medium` or higher
([agent-create-pr](../agent-create-pr/SKILL.md#before-a-pr-is-ready-for-review)). Each round reviews the PR's
full diff, except the writing re-check below. Every accepted Critical, High, and Medium finding is fixed by
class before the next round.

- **The round log is the count.** The branch's fix notes
  ([Fixing an accepted finding](#fixing-an-accepted-finding)) open with a round log: one line per
  round with its number, the commit it reviewed, and its accepted counts by severity. A session
  reads it before anything else on the branch, numbers the next round from it, and counts the
  Medium cap from it.
- **A clean round ends the loop.** A round that accepts no Critical, High, or Medium finding ends
  it. After it, change nothing in the PR's diff, fix no Lows or Nits, and run no further rounds.
  Mark the PR ready on exactly the commit that round reviewed, once every other prerequisite in
  [Before a PR is ready for review](../agent-create-pr/SKILL.md#before-a-pr-is-ready-for-review)
  holds, `ci-passed` green on that commit included; the remaining Lows and Nits go in the report
  to the owner, not into new commits.
- **A later change reopens the loop.** Any change to the PR's diff after the loop ends moves the PR back to
  draft and reopens the loop, whichever way the loop ended. The change may be to code, config, docs or rules.
  After a mechanical rebase, the rebased commit stands in for the reviewed one. Changes that reopen the loop
  include:
  - a fix for a failed check or dev scenario;
  - a fix for a review comment on a ready PR;
  - a change the user asks for;
  - a rebase that is not mechanical. A rebase onto `main` is mechanical when all of these hold:
    - every commit applies without a conflict;
    - `git range-diff` from the reviewed commits to the rebased ones shows no patch changed;
    - nothing the rebase brings in from `main` changes how the PR's changes behave.
- **Critical and High have no round cap.** Keep fixing and re-reviewing until a round accepts none.
- **Mediums get at most three rounds.** A round numbered 3 or later can end with no Critical or High but with
  Mediums remaining. Fix that round's writing Mediums as the next bullet says, then stop. Report that round's
  other remaining Mediums to the owner, each with its title, `file:line`, and scenario, and ask for consent to
  downgrade them to Low. With that consent, record each downgraded finding in the fix notes, after the round
  log, with its title, `file:line`, scenario, and the round it was downgraded in. When the round accepted no
  writing Medium, mark the PR ready on that round's commit. When it accepted one, the next bullet says on
  which commit the PR is marked ready. Either way, the conditions after a clean round apply, and the diff
  takes no other changes. List the downgraded findings in the report to the owner. Without that consent,
  wait for the owner's direction. The rule also applies to a round in a reopened loop.
- **A writing Medium is fixed in the PR at any round.** A writing Medium is a Medium that breaks
  plain-writing. It is fixed in the PR in every round, including round 3 and every later round, and it is
  never downgraded.
  - A round can end the loop when every Medium it accepts is a writing Medium. It must accept no
    Critical or High. The loop then ends once those Mediums are fixed and re-checked.
  - The re-check is one more review round, limited to the changed passages. A changed passage can be in a
    file, the PR title or description, or a commit message. The re-check round also copies the `.pr.body` and
    `.commits` that the round before it saved, as `.reviewed.pr.body` and `.reviewed.commits`. The round's
    reviewers compare each rewritten passage with the text that it replaces. They check that each passage keeps
    every fact and meets the standard.
  - A writing Medium that the re-check round accepts is fixed in turn. The owning agent then checks that last
    fix in current-agent mode, confirming that each changed passage keeps every fact, and records that
    check in the round log.
  - The PR is marked ready on the commit that holds the last fix, once `ci-passed` is green on it. When the
    last fix changes only the PR title or description, the PR is marked ready on the commit that the re-check
    round reviewed. That commit also needs a green `ci-passed`. Each round and fix is recorded in the round
    log.
- **A downgrade stays while the finding does.** A later round that finds a recorded downgraded
  finding again, with the same scenario and no greater impact, grades it Low and does not raise it
  as Medium again. When a later change widens its scenario or raises its impact, the round grades
  it afresh by the severity guide.

## Non-negotiable rules

- Walk every applicable checklist section; name any you could not walk under `Not verified`.
- Every finding is evidenced in code, config, tests, the PR title or description, or a commit message at the
  recorded head. Every finding but a style one names the scenario that triggers it. A finding with no
  reachable scenario is dropped.
- A safety or process rule violation is at least High and an active bypass is Critical; any
  other rule or skill is graded by its impact, per the severity guide.
- Local Markdown only: never post a review comment, and never apply a suggested fix without an
  explicit follow-up request.
