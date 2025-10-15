#!/usr/bin/env python3
import subprocess
import argparse
import random
import os
import sys
from datetime import datetime, timedelta
from gitrw import __version__, __title__, __description__


def run(cmd):
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"Error: {cmd}\n{r.stderr}")
    return r.stdout.strip()


def main():
    p = argparse.ArgumentParser(
        prog=__title__,
        description=__description__,
        epilog="Warning: This rewrites Git history. Use with caution.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    p.add_argument("--version", action="version", version=f"{__title__} {__version__}")
    p.add_argument(
        "--count", type=int, required=True, help="number of recent commits to rewrite"
    )
    p.add_argument(
        "--start",
        type=str,
        required=True,
        help="start date (format: 'YYYY-MM-DD HH:MM:SS')",
    )
    p.add_argument(
        "--min-hours",
        type=float,
        default=3.0,
        help="minimum hours between commits (default: 3.0)",
    )
    p.add_argument(
        "--max-hours",
        type=float,
        default=18.0,
        help="maximum hours between commits (default: 18.0)",
    )
    p.add_argument(
        "--dry-run", action="store_true", help="preview changes without applying them"
    )
    args = p.parse_args()

    run("git rev-parse --git-dir")

    commits = run(f"git log -n {args.count} --pretty=format:%H").splitlines()
    commits.reverse()

    dt = datetime.fromisoformat(args.start.replace("T", " "))
    dates = []

    for i, h in enumerate(commits):
        if i > 0:
            dt += timedelta(
                hours=random.uniform(args.min_hours, args.max_hours),
                minutes=random.randint(0, 59),
                seconds=random.randint(0, 59),
            )
        dates.append(dt.strftime("%Y-%m-%d %H:%M:%S"))

    if args.dry_run:
        print("DRY RUN - No changes will be made\n")
        for i, (h, d) in enumerate(zip(commits, dates)):
            subj = run(f"git log -1 --pretty=format:%s {h}")
            print(f"{i+1}. {h[:8]}: {d} - {subj}")
        print("\nRun without --dry-run to apply changes")
        return

    branch = run("git symbolic-ref --short HEAD")
    backup = f"backup-{datetime.now().strftime('%Y%m%d-%H%M%S')}"
    run(f"git tag {backup}")
    run(f"git reset --hard HEAD~{args.count}")

    for h, d in zip(commits, dates):
        env = os.environ.copy()
        env["GIT_COMMITTER_DATE"] = d
        env["GIT_AUTHOR_DATE"] = d

        subprocess.run(
            f"git cherry-pick {h}",
            shell=True,
            env=env,
            check=True,
            capture_output=True,
            text=True,
        )
        subprocess.run(
            f'git commit --amend --no-edit --date="{d}"',
            shell=True,
            env=env,
            check=True,
            capture_output=True,
            text=True,
        )

    print(run(f'git log -n {args.count} --pretty=format:"%h | %ai | %s"'))
    print(f"\nBackup: {backup}")
    print(f"Revert: git reset --hard {backup} && git tag -d {backup}")
    print(f"Push: git push origin {branch} --force")


if __name__ == "__main__":
    main()
