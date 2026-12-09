# code based on https://introcs.cs.princeton.edu/python/code/stdlib-python.zip
# as downloaded in dec 2017

"""picture.py.

The picture module defines the Picture class.

"""

# -----------------------------------------------------------------------

from typing import overload

try:
    import pygame
except ModuleNotFoundError as exc:
    if exc.name == "pygame":
        exc.add_note('Install the visual extra with uv add "itu.algs4[visual]".')
    raise

from itu.algs4.stdlib import color as color

# -----------------------------------------------------------------------

_DEFAULT_WIDTH = 512
_DEFAULT_HEIGHT = 512

# -----------------------------------------------------------------------


class Picture:
    """A Picture object models an image.

    It is initialized such that it has a given width and height and
    contains all black pixels. Subsequently you can load an image from a
    given JPG or PNG file.

    """

    @overload
    def __init__(self) -> None: ...

    @overload
    def __init__(self, arg1: str) -> None: ...

    @overload
    def __init__(self, arg1: int, arg2: int) -> None: ...

    def __init__(self, arg1: str | int | None = None, arg2: int | None = None) -> None:
        """If both arg1 and arg2 are None, then construct self such that it is
        all black with _DEFAULT_WIDTH and height _DEFAULT_HEIGHT.

        If arg1 is not None and arg2 is None, then construct self by
        reading from the file whose name is arg1. If neither arg1 nor
        arg2 is None, then construct self such that it is all black with
        width arg1 and and height arg2.

        """
        if (arg1 is None) and (arg2 is None):
            maxW = _DEFAULT_WIDTH
            maxH = _DEFAULT_HEIGHT
            self._surface = pygame.Surface((maxW, maxH))
            self._surface.fill((0, 0, 0))
        elif isinstance(arg1, str) and (arg2 is None):
            try:
                self._surface = pygame.image.load(arg1)
            except pygame.error as e:
                raise OSError() from e
        elif isinstance(arg1, int) and isinstance(arg2, int):
            maxW = arg1
            maxH = arg2
            self._surface = pygame.Surface((maxW, maxH))
            self._surface.fill((0, 0, 0))
        else:
            raise ValueError()

    # -------------------------------------------------------------------

    # -------------------------------------------------------------------

    def save(self, f: str) -> None:
        """Save self to the file whose name is f."""
        pygame.image.save(self._surface, f)

    # -------------------------------------------------------------------

    def width(self) -> int:
        """Return the width of self."""
        result = self._surface.get_width()
        assert isinstance(result, int)
        return result

    # -------------------------------------------------------------------

    def height(self) -> int:
        """Return the height of self."""
        result = self._surface.get_height()
        assert isinstance(result, int)
        return result

    # -------------------------------------------------------------------

    def get(self, x: int, y: int) -> color.Color:
        """Return the color of self at location (x, y)."""
        pygameColor = self._surface.get_at((x, y))
        return color.Color(pygameColor.r, pygameColor.g, pygameColor.b)

    # -------------------------------------------------------------------

    def set(self, x: int, y: int, c: color.Color) -> None:
        """Set the color of self at location (x, y) to c."""
        pygameColor = pygame.Color(c.getRed(), c.getGreen(), c.getBlue(), 0)
        self._surface.set_at((x, y), pygameColor)
