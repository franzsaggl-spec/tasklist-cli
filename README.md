# tasklist-cli

Simple, fast CLI task manager with JSON-first output for automation.

## Features

- Add, list, complete, remove, and clear tasks
- JSON output by default (good for agents/scripts)
- Local file storage
- Background auto-update on CLI usage (native install path)

## Install

### Native install (recommended)

macOS / Linux / WSL:

```bash
curl -fsSL https://raw.githubusercontent.com/franzsaggl-spec/tasklist-cli/main/scripts/install.sh | bash
```

Windows PowerShell:

```powershell
irm https://raw.githubusercontent.com/franzsaggl-spec/tasklist-cli/main/scripts/install.ps1 | iex
```

Windows CMD:

```cmd
curl -fsSL https://raw.githubusercontent.com/franzsaggl-spec/tasklist-cli/main/scripts/install.cmd -o install.cmd && install.cmd && del install.cmd
```

### Other distribution channels

- Homebrew: `brew install --cask tasklist-cli`
- WinGet: `winget install franzsaggl-spec.TasklistCli`

## Usage

```bash
tasklist add "buy milk"
tasklist add "write report" --priority high
tasklist list
tasklist done 1
tasklist list --done
tasklist remove 2
tasklist clear --yes
```

Use human-friendly output when needed:

```bash
tasklist list --no-json
```

## Configuration

- `TASKLIST_DB_PATH` — path to task DB file
- `TASKLIST_DISABLE_AUTO_UPDATE=1` — disable background auto-update

Default DB path:

- Linux/macOS: `~/.tasklist/tasks.json`
- Windows: `%USERPROFILE%\.tasklist\tasks.json`

## Development

```bash
uv sync --extra dev
./scripts/pre-commit-check.sh
```

Validation includes:

- Ruff (format + lint)
- MyPy (strict)
- Integration tests + coverage gate
