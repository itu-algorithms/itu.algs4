# Algs4 library for Python 3

`itu.algs4` is a Python 3 port of the Java code in [Algorithms, 4th Edition](https://algs4.cs.princeton.edu/home/).

[![Build Status](https://github.com/itu-algorithms/itu.algs4/workflows/check/badge.svg)](https://github.com/itu-algorithms/itu.algs4/actions)
[![Documentation Status](https://readthedocs.org/projects/itualgs4/badge/?version=latest)](https://itualgs4.readthedocs.io/en/latest/?badge=latest)

## Target audience

`itu.algs4` is intended for instructors and students who wish to follow the textbook [Algorithms, 4th Edition](https://algs4.cs.princeton.edu/home/) by Sedgewick and Wayne.
It was first created in 2018 by teaching assistants and instructors at [ITU Copenhagen](https://algorithms.itu.dk), where the introductory course on Algorithms and Data Structures is taught bilingually in Java and Python 3.

## Installation

Install uv using the instructions for your operating system. uv downloads the Python interpreter and creates a project environment for you. [Install uv](https://docs.astral.sh/uv/getting-started/installation/).

### Using the library in a course project

The repository pins PyPy 7.3.23 (Python 3.11.15), the interpreter used by [Open Kattis](https://open.kattis.com/languages/python3). Use the same interpreter for a new course project.

```bash
uv init --python 3.11 ads-solutions
cd ads-solutions
uv python pin pypy@3.11.15
uv add itu.algs4
uv run python -c "from itu.algs4.stdlib import stdio; stdio.writeln('Hello World!')"
```

This prints `Hello World!`. Run a solution from this directory with `uv run solution.py`. To upgrade the library, run `uv lock --upgrade-package itu.algs4` followed by `uv sync`.

### Running the repository examples

Clone or download this repository, then run these commands from the directory containing `pyproject.toml`. The `--no-dev` flag installs just the library.

```bash
uv sync --locked --no-dev
uv run --no-dev examples/hello_world.py
```

For the test suite, development tools, and documentation build, see the [contributor guide](CONTRIBUTING.md).

### Optional graphics and audio

The algorithms and numerical statistics work without multimedia packages. In this checkout, the `visual` extra enables images, drawing, and plotting. The `audio` extra enables sound. Both install `pygame-ce`. The right-click save dialog in `stddraw` also uses Tkinter. You can save directly to a filename with `stddraw.save("drawing.png")`. Choose the extra your script uses.

```bash
uv run --extra visual your_drawing.py
uv run --extra audio your_audio.py
```

To use this checkout from a separate course project, run `uv add --extra visual ../itu.algs4` or `uv add --extra audio ../itu.algs4`, adjusting the path to your copy. PyPI release 0.2.5 uses the older multimedia dependencies.

## Package structure

The Python package `itu.algs4` has a hierarchical structure with seven sub-packages:

- [itu.algs4.fundamentals](itu/algs4/fundamentals)
- [itu.algs4.sorting](itu/algs4/sorting)
- [itu.algs4.searching](itu/algs4/searching)
- [itu.algs4.graphs](itu/algs4/graphs)
- [itu.algs4.strings](itu/algs4/strings)
- [itu.algs4.stdlib](itu/algs4/stdlib)
- [itu.algs4.errors](itu/algs4/errors)

While deep nesting of packages is normally [discouraged](https://peps.python.org/pep-0423/#avoid-deep-nesting) in Python, an important design goal of `itu.algs4` was to mirror the structure of the original Java code.
The first five packages correspond to the first five chapters of [Algorithms, 4th Edition](https://algs4.cs.princeton.edu/home/). The `stdlib` package is based on the one from the related book [Introduction to Programming in Python](https://introcs.cs.princeton.edu/python/). The package `errors` contains some exception classes.

All filenames and package names have been written in lower_case style with underscores instead of the CamelCase style of the Java version. For example `EdgeWeightedDigraph.java` has been renamed to `edge_weighted_digraph.py`. Class names still use CamelCase though, which is consistent with naming conventions in Python.

## Examples

The directory [examples/](examples) contains examples, some of which are
described here.

### Hello World

A simple program, stored as a file [hello_world.py](examples/hello_world.py), looks like this:

```python
from itu.algs4.stdlib import stdio

stdio.write("Hello World!\n")
```

From the repository root, run `uv run --no-dev examples/hello_world.py`.

### Sort numbers

A slightly more interesting example is
[sort-numbers.py](examples/sort-numbers.py):

```python
from itu.algs4.sorting import merge
from itu.algs4.stdlib import stdio

"""
Reads a list of integers from standard input.
Then prints it in sorted order.
"""
L = stdio.readAllInts()

merge.sort(L)

if len(L) > 0:
    stdio.write(L[0])
for i in range(1, len(L)):
    stdio.write(" ")
    stdio.write(L[i])
stdio.writeln()
```

This code uses the convenient function `stdio.readAllInts()` to read the
integers (separated by whitespaces) from the standard input and put them in the
array `L`. It then sorts the elements of the array. Finally, it outputs the
sorted list -- the code to do so is somewhat less elegant to get the whitespace
exactly right. (Of course, advanced Python users know more concise ways to
produce the same output: `print(" ".join(map(str, L)))`)

### Import classes

You can import classes, such as the class EdgeWeightedDigraph, with

```python
from itu.algs4.graphs.edge_weighted_digraph import EdgeWeightedDigraph
```

## Documentation

The documentation can be found [here](https://itualgs4.readthedocs.io/en/latest/).

You can use Python's built-in `help` function on any package, sub-package, public class, or function to get a description of what it contains or does. This documentation should also show up in your IDE of choice.
For example `help(itu.algs4)` yields the following:

```
Help on package itu.algs4 in itu:

NAME
    itu.algs4

PACKAGE CONTENTS
    errors (package)
    fundamentals (package)
    graphs (package)
    searching (package)
    sorting (package)
    stdlib (package)
    strings (package)

FILE
    (built-in)
```

## Development

`itu.algs4` has known bugs and has not been tested systematically. We are open to pull requests, and in particular, we appreciate the contribution of high-quality test cases, bug-fixes, and coding style improvements. For more information, see the [CONTRIBUTING.md](CONTRIBUTING.md) file.

## Contributors

- Andreas Holck Høeg-Petersen
- Anton Mølbjerg Eskildsen
- Frederik Haagensen
- Holger Dell
- Martino Secchi
- Morten Keller Grøftehauge
- Morten Tychsen Clausen
- Nina Mesing Stausholm Nielsen
- Otto Stadel Clausen
- Riko Jacob
- Thore Husfeldt
- Viktor Shamal Andersen

## License

This project is licensed under the GNU General Public License, version 3 or later. See the [LICENSE](LICENSE) file for details.

## Links to other projects

- [algs4](https://github.com/kevin-wayne/algs4/) is the original Java implementation by Sedgewick and Wayne.
- The textbook [Introduction to Programming in Python](https://introcs.cs.princeton.edu/python/) by Sedgewick, Wayne, and Dondero has a somewhat different approach from [Algorithms, 4th Edition](https://algs4.cs.princeton.edu/home/), and is therefore not suitable for a bilingual course. Nevertheless, our code in [itu/algs4/stdlib/](itu/algs4/stdlib/) is largely based on the [source code](https://introcs.cs.princeton.edu/python/code/) associated with that book.
- [pyalgs](https://github.com/chen0040/pyalgs) is a Python port of `algs4` that uses a more idiomatic Python coding style. In contrast, our port tries to stay as close to the original Java library and the course book’s Java implementations as possible, so that it can be used with less friction in a bilingual course.
- [Scala-Algorithms](https://github.com/garyaiki/Scala-Algorithms) is a Scala port of `algs4`.
- [Algs4Net](https://github.com/nguyenqthai/Algs4Net) is a .NET port of `algs4`.
