# gitrw

Rewrite Git commit dates with ease.

## Installation

```bash
pip install gitrw
```

Or install from source:

```bash
git clone https://github.com/hdytrfli/gitrw.git
cd gitrw
poetry install
```

## Usage

Rewrite the last N commits with new dates:

```bash
gitrw --count 11 --start "2025-10-02 02:00:41"
```

### Options

- `--count`: Number of recent commits to rewrite (required)
- `--start`: Start date in format 'YYYY-MM-DD HH:MM:SS' (required)
- `--min-hours`: Minimum hours between commits (default: 3.0)
- `--max-hours`: Maximum hours between commits (default: 18.0)
- `--dry-run`: Preview changes without applying them

### Examples

Preview changes before applying:

```bash
gitrw --count 11 --start "2025-10-02 02:00:41" --dry-run
```

Rewrite last 5 commits starting from a specific date:

```bash
gitrw --count 5 --start "2025-01-01 09:00:00"
```

With custom time intervals:

```bash
gitrw --count 10 --start "2025-01-01 09:00:00" --min-hours 2 --max-hours 12
```

## How it works

1. Creates a backup tag of your current state
2. Resets to before the N commits
3. Cherry-picks each commit with new dates
4. Shows results and revert instructions

## Reverting changes

If you need to undo the changes:

```bash
git reset --hard backup-YYYYMMDD-HHMMSS && git tag -d backup-YYYYMMDD-HHMMSS
```

The backup tag name will be shown after running gitrw.

## Warning

⚠️ This rewrites Git history and changes commit hashes. Only use on branches you haven't pushed yet, or be prepared to force-push.

## Development

### Setup

```bash
poetry install
```

### Run locally

```bash
poetry run gitrw --help
```

### Bump version

```bash
# Patch: 1.0.0 -> 1.0.1
poetry run bump2version patch

# Minor: 1.0.0 -> 1.1.0
poetry run bump2version minor

# Major: 1.0.0 -> 2.0.0
poetry run bump2version major
```

### Build and publish

```bash
poetry build
poetry publish
```

## License

MIT
