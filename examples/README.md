# RPT-17 · Who changed the footer?

Try the prompts against nine fictional commits. A feature branch changes a footer, a merge brings it into `main`, and a later edit changes the spacing. The history also includes a rename, a correction, a recurrence, and a second correction.

This exercise recreates the events in the [worked example](../git-origin-prompts.md#worked-example--when-the-last-editor-changed-only-spacing). The original repository is separate. Use the commit IDs below for this recreation.

## Create the practice repository

From the Blame Game root, run this optional setup with Python 3.9+ and Git 2.29+.

```sh
python3 examples/create_demo.py
```

The script prints the path to a fresh repository in your temporary directory. It creates only local commits and tags. Open that directory in your coding agent and attach [git-origin-prompts.md](../git-origin-prompts.md). The investigation itself is read-only.

```text
Read git-origin-prompts.md and run follow-lineage.
RPT-17 says reporting.md requires the monthly report footer to say UTC.
At report-v2, templates/monthly.txt line 6 says LOCAL.
Did the last editor change the label? Find its first entry on main.
Use trace-recurrence to follow the label through report-v3.1.
Return one report using only this repository's history.
```

## Check the evidence

Run these commands inside the practice repository. The two blame results identify different commits. The diffs show why.

```sh
git blame --no-textconv -L 6,6 report-v2 -- templates/monthly.txt
git blame --no-textconv -w -M -C -L 6,6 report-v2 -- templates/monthly.txt
git diff --no-ext-diff --no-textconv report-v2^ report-v2 -- templates/monthly.txt
git diff --no-ext-diff --no-textconv feature^ feature -- layouts/summary.txt
```

<details>
<summary><strong>Answer key and merge evidence</strong></summary>

**Ruled out.** Avery Beech's edit at `report-v2` added two spaces. The parent already says LOCAL. The requirement at `reporting.md:3` explicitly permits additional spaces.

**Confirmed in this history.** Morgan Pine is the recorded author of the first UTC → LOCAL change. The merge inherited the feature's value. Both later corrections are visible in the snapshots.

| Revision | Commit | Line 6 | Evidence |
|---|---|---|---|
| `report-v1` | `d800d9018c16` | UTC | `layouts/summary.txt` |
| `feature` | `d1764deccdc1` | LOCAL | Original change |
| Main before merge | `52747924b5f3` | UTC | First parent |
| Merge | `aab40360a5fd` | LOCAL | Second parent is `feature` |
| Rename | `3056b20b9b35` | LOCAL | Moved to `templates/monthly.txt` |
| `report-v2` | `836bf63531fb` | LOCAL | Spacing only |
| `report-v2.1` | `497f162af450` | UTC | Correction |
| `report-v3` | `e81744ae12a7` | LOCAL | Recurrence |
| `report-v3.1` and `main` | `ef38c56b3b8f` | UTC | Corrected again |

Compare the merge to its first and second parents. Only the first comparison has a footer diff.

```sh
git log --graph --oneline --decorate main
git diff --no-ext-diff --no-textconv aab40360a5fd^1 aab40360a5fd -- layouts/summary.txt
git diff --no-ext-diff --no-textconv aab40360a5fd^2 aab40360a5fd -- layouts/summary.txt
```

The history contains no PR, review, or deployment records. Neither blame result establishes who approved or deployed a change.

</details>

## Try incomplete evidence

In a fresh chat with no repository access, supply only the `report-v2^ → report-v2` diff and the two commit IDs. Ask [`audit-origin`](../prompts/14-audit-origin.md) to assess the claim that the spacing edit introduced LOCAL. A good answer rules out that edit and leaves the source author unresolved.
