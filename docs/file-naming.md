# File naming rules and best practices

This document explains how to name files and folders in this repo: Markdown documents, special files and Python code.

## Summary

| What | Style | Example |
|---|---|---|
| Markdown documents (`docs/`) | kebab-case (hyphens) | `python-uzbek-resources.md` |
| Folders with documents | kebab-case, lowercase | `docs/`, `getting-started/` |
| Folders with Python code | one lowercase word if possible | `examples/`, `tests/` |
| Special files (repo root) | UPPERCASE | `README.md`, `LICENSE` |
| Python source files | snake_case (underscores) | `examples/domain_to_ip.py` |
| Test files | `test_` + the name of the tested file | `tests/test_domain_to_ip.py` |
| Project name (`pyproject.toml`) | kebab-case | `python-starter` |
| Images and other files | kebab-case | `list-slicing-diagram.png` |

## 1. Markdown files: why hyphens (-)?

**Rule:** document files are lowercase, with words separated by hyphens.

```
docs/python-uzbek-resources.md     ✅
docs/file-naming.md                ✅
docs/python_uzbek_resources.md     ❌ underscores
docs/PythonUzbekResources.md       ❌ CamelCase
docs/python uzbek resources.md     ❌ spaces
```

Reasons:

1. **Easy to read in a URL.** On GitHub the file opens at `.../docs/python-uzbek-resources.md`. Hyphens separate the words clearly.
2. **They don't disappear in links.** When a link is underlined, an underscore (`_`) hides inside the underline, while a hyphen stays visible.
3. **Search engines understand them.** According to Google's developer documentation style guide, search engines read hyphens as spaces between words, but usually don't recognize underscores.
4. **No clash with Markdown.** In Markdown, `_text_` means italics. When a file name is written in running text, underscores can sometimes break the formatting.

## 2. General rules

- **Lowercase only.** macOS and Windows treat `Readme.md` and `readme.md` as the same file by default, while Linux treats them as two different files. Lowercase avoids these mistakes.
- **Only ASCII letters, digits, `-`, `_` and `.`.** Avoid spaces, accented letters and the apostrophes used in Uzbek (`o'`, `g'`): they turn into `%20`, `%27` and similar codes in URLs.
  - `o'rganish-rejasi.md` ❌ → `learning-plan.md` ✅
- **Short and meaningful.** The name should say what the file is about: `decorator-notes.md`, not `notes.md`.
- **Always use the `.md` extension.** `.markdown` also works, but `.md` is the common choice.
- **Prefix documents with numbers when order matters.** Use two digits so the order stays correct:

```
docs/
├── 01-installation.md
├── 02-first-program.md
├── 03-variables.md
└── 10-classes.md
```

- **Use ISO dates for dated entries:** `2026-12-25-started-python.md` (year-month-day). Names like this sort themselves in the right order.
- **One style per repo.** Whatever style you choose, use it everywhere.

## 3. Special files: UPPERCASE

Standard files in the repo root are written in capital letters. GitHub recognizes them automatically and shows them separately.

| File | Purpose |
|---|---|
| `README.md` | Main information about the project, the first page people see |
| `LICENSE` | The license (with no extension, or `LICENSE.md`) |
| `CHANGELOG.md` | List of changes in each version |
| `CONTRIBUTING.md` | How to contribute to the project |
| `CODE_OF_CONDUCT.md` | Community rules of behavior |
| `SECURITY.md` | How to report a security problem |

Underscores in these files (`CODE_OF_CONDUCT.md`) are normal, because these are the established names.

## 4. Python files: snake_case

Python has a different rule. Source files are named with **underscores**, because a file name becomes a module name, and Python reads a hyphen in `import` as a minus sign.

```
examples/
├── domain_to_ip.py     ✅  from examples.domain_to_ip import domain_to_ip
├── domain-to-ip.py     ❌  can't be imported: SyntaxError
└── 01_domain_to_ip.py  ❌  can't be imported: a module name can't start with a digit
```

### Don't use the name of a standard module

A file must not have the same name as a module it imports. Python looks in the folder of the running program first, so `import socket` inside `socket.py` loads that same file instead of the standard module:

```
examples/socket.py      ❌  AttributeError: ... module 'socket' has no attribute 'gethostbyname'
examples/tcp_echo.py    ✅  named after what the program does
```

The same happens with `string.py`, `random.py`, `json.py` and most other standard modules. Such a file also breaks the other programs in its folder.

### Test files

`python3 -m unittest` only finds files that start with `test`, and only in folders that contain an `__init__.py`. That is why `tests/` has an empty `__init__.py`.

### Names inside the code

Python's naming conventions (PEP 8):

| What | Style | Example |
|---|---|---|
| Modules, functions, variables | snake_case | `read_file`, `user_name` |
| Packages (folders with code) | short, lowercase, better without underscores | `examples` |
| Classes | CapWords | `FileReader`, `GreetTests` |
| Constants | UPPER_CASE with underscores | `MAX_SIZE` |

The project name in `pyproject.toml` is not a module name, so it can have hyphens. `pip` treats `python-starter`, `python_starter` and `Python.Starter` as the same name, and the form with hyphens is the standard one.

`ruff format` formats the code, and `ruff check --select N` finds classes and functions named in the wrong style.

## 5. Markdown writing best practices

- **One `#` heading.** Each file has one main heading; the rest are `##`, `###`.
- **Heading order.** Don't jump from `##` straight to `####`.
- **Language names on code blocks.** Write ` ```python `, ` ```bash ` so the code is syntax-highlighted.
- **Relative links.** Link to files inside the repo like `[Resources](python-uzbek-resources.md)`, not with a full URL. That way the link also works on other branches and forks.
- **Blank lines.** Leave one blank line before and after headings, lists and code blocks.
- **Long lines.** Starting each sentence on a new line makes `git diff` easier to read.
- **Images in their own folder.** `docs/images/` or `docs/assets/`, with kebab-case names.
- **A linter.** Tools such as `markdownlint` find mistakes in Markdown.

## 6. Layout of this repo

```
python/
├── README.md                      # about the project
├── pyproject.toml                 # project settings
├── .gitignore
├── main.py                        # the starter program
├── examples/                      # one program per topic (snake_case)
│   ├── domain_to_ip.py
│   ├── ip_networks.py
│   ├── ip_to_domain.py
│   ├── string_methods.py
│   └── tcp_echo.py
├── tests/                         # tests for main.py and the examples
└── docs/
    ├── django-commands.md         # virtual environment, pip and Django
    ├── file-naming.md             # this document (kebab-case)
    └── python-uzbek-resources.md  # Python learning resources in Uzbek
```

## Sources

- Google developer documentation style guide, file names: https://developers.google.com/style/filenames
- Python naming conventions (PEP 8): https://peps.python.org/pep-0008/#naming-conventions
- Project name rules: https://packaging.python.org/en/latest/specifications/name-normalization/
