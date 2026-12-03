# code-janitor

code-janitor is an early-stage Python project. At this time, it has one tool, `RepoMapper`. `RepoMapper` scans a folder for Python files and lists the functions and classes in each file.

## Status

This project is an early work in progress. The only working code is `RepoMapper` in `src/core/mapper.py`. The file `src/utils/config.py` is empty. The repository has no tests.

## What RepoMapper does

`RepoMapper(target_path).get_skeleton()` scans `target_path` and all of its subfolders. It reads each file that ends in `.py` and parses it with the Python `ast` module.

The result is a dictionary. Each key is the path of a Python file, and the path starts with `target_path`. Each value has these fields:

- `functions`: the names of the functions in the file. This list includes methods and nested functions.
- `classes`: the names of the classes in the file.
- `file_size`: the size of the file in bytes.

If a file has a syntax error, `RepoMapper` prints `Skipping <file> due to syntax error.` Then it continues with the next file.

## Tech stack

- Python 3.11, from `environment.yml`.
- Conda, for the environment in `environment.yml`.
- `src/core/mapper.py` imports only the Python standard library (`ast`, `os` and `json`).

`environment.yml` also lists `google-generativeai`, `rich`, `python-dotenv` and `libcst`. The current code does not import these packages.

## Getting started

### Prerequisites

- Conda, to create the environment from `environment.yml`.
- To use only `RepoMapper`, Python 3.11 is enough. `RepoMapper` does not need the packages in `environment.yml`.

### Install

1. Clone the repository:

   ```bash
   git clone https://github.com/georgeagie/code-janitor.git
   cd code-janitor
   ```

2. Create the Conda environment:

   ```bash
   conda env create -f environment.yml
   ```

   Note: This step is not tested with Conda yet.

3. Activate the environment:

   ```bash
   conda activate code-janitor
   ```

## Usage

Run this code with `python3` from the root of the repository. Replace `sample_project` with the folder that you want to scan.

```python
import json

from src.core.mapper import RepoMapper

mapper = RepoMapper("sample_project")
print(json.dumps(mapper.get_skeleton(), indent=2))
```

This repository does not include `sample_project`. For example, make a folder `sample_project` that contains one file, `shapes.py`:

```python
class Circle:
    def area(self):
        return 3.14 * self.r ** 2


def describe(shape):
    return type(shape).__name__
```

For this folder, the code prints:

```json
{
  "sample_project/shapes.py": {
    "functions": [
      "describe",
      "area"
    ],
    "classes": [
      "Circle"
    ],
    "file_size": 123
  }
}
```

## Known limits

- `python3 src/core/mapper.py` scans a fixed path that the file sets in `file_path`. This path is a folder on the computer of the author. On other computers, this folder does not exist, so the script prints `{}`.
- `RepoMapper` does not list `async def` functions.
- `RepoMapper` does not skip any folder. For example, it also scans a `.venv` folder.
- `RepoMapper` catches only syntax errors. If Python cannot decode a file with the default text encoding, the scan stops with a `UnicodeDecodeError`.

## Project structure

```text
code-janitor/
├── environment.yml      # Conda environment: Python 3.11 and packages
├── src/
│   ├── core/
│   │   └── mapper.py    # RepoMapper
│   └── utils/
│       └── config.py    # Empty at this time
├── .gitignore
└── README.md
```
