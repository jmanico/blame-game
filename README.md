# Blame Game

**15 read-only Git prompts for AppSec teams.** Start with a reported finding, regression, or pull request. Trace the change to its earliest supported origin, see when it reached a branch, and check whether a fix held.

[Full guide](git-origin-prompts.md) · [Copy a prompt](#choose-a-prompt) · [JSON catalog](git-origin-prompts.json) · [Try the demo](examples/README.md)

## Quick start

1. Open a coding agent in the repository whose history you want to examine. Give it read access to the relevant commits and records.
2. Attach [git-origin-prompts.md](git-origin-prompts.md). No installation is required.
3. Replace the fictional details below with your case. Include the expected behavior, what was reported, and a revision or record you trust.

```text
Read git-origin-prompts.md and run trace-origin.
SEC-217 reports that audit exports retained data for 7 days instead
of the required 30. The report points to config/archive.yml at v2.4.
Did PR #842 introduce it? Trace the original change, its first entry
on main, and any later correction. Include the recorded participants.
```

**Using chat?** Open a prompt below, copy the code block, then send your case as a second message. If the agent has no history access, supply the relevant diffs and records with sensitive details removed.

## Choose a prompt

Start with [`trace-origin`](prompts/00-trace-origin.md) when several clues point in different directions. It includes the other 14 prompts and selects the ones the case needs.

| Starting point | Prompt | Question |
|---|---|---|
| Ticket, incident, or scan result | [`trace-finding`](prompts/01-trace-finding.md) | Did the code change when the alert first appeared? |
| Pull request | [`assess-pr`](prompts/02-assess-pr.md) | What did the PR propose, inherit, and actually land? |
| Fix or patch | [`trace-fix`](prompts/03-trace-fix.md) | How far back can we trace the pre-fix state? |
| File or line | [`follow-lineage`](prompts/04-follow-lineage.md) | Did a rename, copy, or reformat obscure the origin? |
| Missing requirement | [`trace-removal`](prompts/05-trace-removal.md) | Was it removed, replaced, or introduced as a requirement later? |
| Interacting changes | [`trace-combination`](prompts/06-trace-combination.md) | When were all the documented prerequisites present? |
| Named dependency and advisory | [`trace-dependency`](prompts/07-trace-dependency.md) | Which change selected that exact version? |
| Setting or flag | [`trace-config`](prompts/08-trace-config.md) | Which default, override, or selection rule changed? |
| Merge or rewritten history | [`trace-integration`](prompts/09-trace-integration.md) | How did the change reach the target branch? |
| Regression or revert | [`trace-recurrence`](prompts/10-trace-recurrence.md) | Was there a verified correction before it returned? |
| Two revisions or CI records | [`trace-range`](prompts/11-trace-range.md) | How tightly can we bound the transition? |
| Branches, tags, or backports | [`trace-releases`](prompts/12-trace-releases.md) | Which snapshots contain the change or the fix? |
| Attribution or review history | [`trace-participants`](prompts/13-trace-participants.md) | Which roles do the records support? |
| Disputed conclusion | [`audit-origin`](prompts/14-audit-origin.md) | Does the attribution survive an independent check? |

## What a report looks like

In the [worked example](git-origin-prompts.md#worked-example--when-the-last-editor-changed-only-spacing), ordinary blame points to the person who aligned a footer. Comparing historical snapshots tells a more useful story.

| Event | Footer before → after | Conclusion |
|---|---|---|
| Feature change | UTC → LOCAL | The label changed here. |
| Merge into `main` | UTC → LOCAL on the first parent, LOCAL → LOCAL on the second | The feature already contained the change. |
| Spacing edit | LOCAL → LOCAL | The last edit changed only formatting. |

The [report format](git-origin-prompts.md#report-format) asks for a verdict on each claim, commit and line references, the strongest alternative, and any missing evidence. With incomplete history, “present by this revision” may be the strongest supported answer.

## Scope and privacy

These prompts cover **one documented issue or specified change**. They direct the agent to preserve the checkout, avoid downloads and code execution, and omit secrets and unnecessary personal data. Use read-only access where available. Prompt text alone cannot enforce permissions.

Git records can establish authorship fields and repository history. Reviews, publication, and deployment each need their own evidence. A commit record alone cannot establish personal fault.

## Using the catalog

[git-origin-prompts.json](git-origin-prompts.json) is an array of objects. Select by `name` or two-digit string `id`. The `prompt` field contains the complete instructions, report format, selected task, and Git reference. The `title`, `starting_evidence`, and fictional `example` fields are for display.

```sh
jq -r '.[] | select(.name == "trace-fix") | .prompt' git-origin-prompts.json
```

To edit the library or run its checks, see [Contributing](CONTRIBUTING.md).
