# CHEETHOS

**Cheetah + Ethos** — the spirit of a cheetah.

A fast terminal UI for programming syntax quick references, built with [Textual](https://textual.textualize.io/).

Supports **Python**, **JavaScript / Node**, **Java**, and **C / C++**. Choose your language in Settings; the preference is saved under `~/.config/cheethos/settings.json`.

## Requirements

- Python **3.10+**
- Packages listed in [`requirements.txt`](requirements.txt) (installed below)

## Install

From the project root:

### Windows (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
pip install -e .
```

### Windows (Command Prompt)

```bat
python -m venv .venv
.venv\Scripts\activate.bat
python -m pip install --upgrade pip
pip install -r requirements.txt
pip install -e .
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
pip install -e .
```

`pip install -e .` installs CHEETHOS in editable mode so `python -m cheethos` and the launcher scripts work from this repo.

## Run

Use a launcher from the project root (they prefer `.venv` / `venv` if present):

| Platform | Command |
|----------|---------|
| Windows CMD | `cheethos.bat` |
| Windows PowerShell | `.\cheethos.ps1` (or `powershell -File .\cheethos.ps1`) |
| macOS / Linux / Git Bash | `./cheethos.sh` |

Make the shell script executable once on Unix-like systems:

```bash
chmod +x cheethos.sh
./cheethos.sh
```

### Alternatives

With the virtual environment activated (or after `pip install -e .`):

```bash
cheethos
```

or:

```bash
python -m cheethos
```

On Windows without activation:

```bat
.venv\Scripts\python.exe -m cheethos
```

## Keys

| Key | Action |
|-----|--------|
| `↑` / `↓` or `k` / `j` | Move between categories |
| `s` | Open settings (choose language) |
| `q` | Quit |

## Layout

- **Left:** category list for the active language
- **Right:** syntax snippets for the selected category
- **Settings (`s`):** switch language and persist the preference

## License

MIT — see [`LICENSE`](LICENSE).
