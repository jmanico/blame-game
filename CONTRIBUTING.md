# Contributing to Blame Game

Edit [git-origin-prompts.md](git-origin-prompts.md) first. It is the source for every copyable prompt and for [the JSON catalog](git-origin-prompts.json). Keep the guide usable as a single attachment.

## Editing the prompts

- Keep existing IDs and names stable. To add a prompt, append the next two-digit ID to the guide's table and prompt sections. Add its link to the [question list](prompts/README.md).
- Follow the existing structure with a numbered heading, a bold title, instructions, and one fictional example in a final blockquote. Keep case details out of the instructions.
- Describe the historical evidence needed to confirm or rule out a claim. Include what to do when the evidence is incomplete. Keep all investigations read-only and limited to the reported case.
- Use invented people, tickets, and repositories in examples. Remove private case details, secrets, and personal contact information from contributions.

## Regenerate and check

From the repository root, use Python 3.9+ and Git 2.29+. No Python packages are required.

```sh
python3 tools/catalog.py
python3 tools/catalog.py --check
python3 -m unittest discover -s tests -v
```

The generator updates the numbered files in `prompts/` and `git-origin-prompts.json`. Review and commit them alongside guide changes. It flags obsolete pages for manual review. The `--check` mode only compares files.

The tests check the prompt contents, documentation links, and [practice history](examples/README.md). They create a disposable local repository and remove it afterward. Run these checks here when maintaining the library. Agents investigating a reported change should use only the read-only instructions in the guide.

## Using prompts in a script

Find the entry you want by name in [the JSON catalog](git-origin-prompts.json). Send its `prompt` text to your assistant, then send your question separately.
