# Development

## Setup

Install [uv](https://docs.astral.sh/uv/getting-started/installation/), then run these commands from the repository root. uv reads the interpreter pin from `.python-version` and installs the package and development tools from `uv.lock`.

```bash
uv sync --locked
uv run python --version
```

## Tests

```bash
uv run python -m unittest discover -s tests
uv run python -m unittest discover -s tests -p test_stack.py
```

The first command runs the full suite. The second runs the stack tests.

## Linting, formatting, and types

```bash
uv run ruff check .
uv run ruff format .
uv check
```

Use `uv run ruff format --check .` to check formatting without applying changes.

Run `uv check --locked --isolated --all-extras` to check the multimedia modules against pygame-ce in a separate environment. The default development environment uses `uv check` on PyPy. The mypy dependency is available on CPython, which its current release requires to run.

## Examples

Client code should be migrated to [examples/](examples).

## Building the documentation

```bash
uv run --locked --no-dev --group docs sphinx-build -b html docs docs/_build/html
```

Open `docs/_build/html/index.html` to read the generated documentation.

## Publishing to PyPI

The release workflow runs `uv build` and `uv publish` when a tag matching `v*` is pushed. To build the source distribution and wheel locally, run `uv build`. The artifacts are written to `dist/`.

## Useful Resources

- the book https://algs4.cs.princeton.edu/home/
- a python version of a similar book https://introcs.cs.princeton.edu/python/home/
- all java code -- good list, includes what needs to be done https://algs4.cs.princeton.edu/code/ https://github.com/kevin-wayne/algs4

## Coding style

https://www.python.org/dev/peps/pep-0008/#prescriptive-naming-conventions

- we have subdirectories for the code, one for each chapter

- if java relies on having different implementations depending on the type:
  Use somehting like

```
class DirectedDFS:
	def __init__(self, G, *s):
```

like in `graphs/directed_dfs.py`

Otherwise we use static factory methods where the name indicates the expected type.
If appropriate we use `isinstance()` and its variants, for example to distinguish undirected and directed graphs.

- things like 'node' are inside classes, no leading underscore

- file names, variables, methods are file_name (and not CamelCase, adjustting from algs4), only classes are CamelCase (PascalCase)

- there is one file per version of an algorithm / data structure (like in algs4), the name, and importantly the docstring, reflects which version it is

- java main becomes `__main__` stuff; follow what is there; adjust the initial comment

- don't replicate imports unless

- lower case letter with underscore
  - like in the book
  - private variables become \_variable_name

- if java has `toString()`, then we have `__repr__()`

- keep the comments from the java code

- if in doubt, we go with the book, not the code on the book web site (keep it simple)

- docstring without formatting

## ideas

- should we include generators (additionally to iterators) everywhere?
