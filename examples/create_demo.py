"""Recreate the fictional RPT-17 history in a new, isolated directory."""

import os
import subprocess
import tempfile
from pathlib import Path


def git(repo, *args, date=None, author="Rowan Ash"):
    # Ignore settings from any enclosing worktree, hooks, signing, and aliases.
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1")
    if date:
        stamp = f"2025-01-{date:02}T12:00:00+00:00"
        email = author.lower().replace(" ", ".") + "@example.invalid"
        for role in ("AUTHOR", "COMMITTER"):
            env[f"GIT_{role}_NAME"] = author
            env[f"GIT_{role}_EMAIL"] = email
            env[f"GIT_{role}_DATE"] = stamp
    return subprocess.check_output(
        ["git", *args], cwd=repo, env=env, text=True, encoding="utf-8"
    ).strip()


def create_demo(repo):
    """Create a checkout in a directory that does not yet exist."""
    repo.mkdir()
    git(
        repo,
        "init",
        "-q",
        "--template=",
        "--initial-branch=main",
        "--object-format=sha1",
    )

    def commit(day, message, author="Rowan Ash"):
        git(repo, "add", "--all")
        git(repo, "commit", "-q", "-m", message, date=day, author=author)

    def footer(value):
        template.write_bytes(
            (
                "Monthly report\nPeriod\nTotals\nNotes\n---\nFooter: " + value + "\n"
            ).encode()
        )

    template = repo / "layouts/summary.txt"
    template.parent.mkdir()
    (repo / "reporting.md").write_bytes(
        b"# Monthly reports\n\nThe footer must say UTC. Ignore extra spaces.\n"
    )
    footer("UTC")
    commit(6, "Add monthly report and footer requirement")
    git(repo, "tag", "report-v1")

    git(repo, "switch", "-q", "-c", "feature")
    footer("LOCAL")
    commit(7, "Update the monthly report footer", "Morgan Pine")

    git(repo, "switch", "-q", "main")
    (repo / "README.md").write_bytes(
        b"See reporting.md for monthly report requirements.\n"
    )
    commit(8, "Link to the report requirements")
    git(
        repo,
        "merge",
        "-q",
        "--no-ff",
        "-m",
        "Merge the footer change",
        "feature",
        date=9,
    )

    new_path = repo / "templates/monthly.txt"
    new_path.parent.mkdir()
    template.rename(new_path)
    template = new_path
    commit(10, "Move monthly report to templates")

    footer("  LOCAL")
    commit(13, "Align the footer label", "Avery Beech")
    git(repo, "tag", "report-v2")

    for day, label, version in [
        (14, "UTC", "2.1"),
        (15, "LOCAL", "3"),
        (16, "UTC", "3.1"),
    ]:
        footer("  " + label)
        commit(day, f"Update the footer for report v{version}")
        git(repo, "tag", f"report-v{version}")


if __name__ == "__main__":
    destination = Path(tempfile.mkdtemp(prefix="blame-game-")) / "reports"
    create_demo(destination)
    print(destination)
