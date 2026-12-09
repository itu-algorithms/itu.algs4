# code based on https://introcs.cs.princeton.edu/python/code/stdlib-python.zip
# as downloaded in dec 2017

"""stddraw.py.

The stddraw module defines functions that allow the user to create a
drawing.  A drawing appears on the canvas.  The canvas appears in the
window.  As a convenience, the module also imports the commonly used
Color objects defined in the color module.

"""

import os
import sys
import time
from collections.abc import Sequence
from typing import Any

try:
    import pygame
    import pygame.font
    import pygame.gfxdraw
except ModuleNotFoundError as exc:
    if exc.name == "pygame":
        exc.add_note('Install the visual extra with uv add "itu.algs4[visual]".')
    raise

from itu.algs4.stdlib.color import (
    BLACK as BLACK,
)
from itu.algs4.stdlib.color import (
    BLUE as BLUE,
)
from itu.algs4.stdlib.color import (
    CYAN as CYAN,
)
from itu.algs4.stdlib.color import (
    DARK_BLUE as DARK_BLUE,
)
from itu.algs4.stdlib.color import (
    DARK_GREEN as DARK_GREEN,
)
from itu.algs4.stdlib.color import (
    DARK_RED as DARK_RED,
)
from itu.algs4.stdlib.color import (
    GREEN as GREEN,
)
from itu.algs4.stdlib.color import (
    MAGENTA as MAGENTA,
)
from itu.algs4.stdlib.color import (
    ORANGE as ORANGE,
)
from itu.algs4.stdlib.color import (
    PINK as PINK,
)
from itu.algs4.stdlib.color import (
    RED as RED,
)
from itu.algs4.stdlib.color import (
    WHITE as WHITE,
)
from itu.algs4.stdlib.color import (
    YELLOW as YELLOW,
)
from itu.algs4.stdlib.color import (
    Color,
)

# -----------------------------------------------------------------------

# Define colors so clients need not import the color module.


# -----------------------------------------------------------------------

# Default Sizes and Values

_BORDER = 0.0
# _BORDER = 0.05
_DEFAULT_XMIN = 0.0
_DEFAULT_XMAX = 1.0
_DEFAULT_YMIN = 0.0
_DEFAULT_YMAX = 1.0
_DEFAULT_CANVAS_SIZE = 512
_DEFAULT_PEN_RADIUS = 0.005  # Maybe change this to 0.0 in the future.
_DEFAULT_PEN_COLOR = BLACK

_DEFAULT_FONT_FAMILY = "Helvetica"
_DEFAULT_FONT_SIZE = 12

_xmin: float | None = None
_ymin: float | None = None
_xmax: float | None = None
_ymax: float | None = None

_fontFamily = _DEFAULT_FONT_FAMILY
_fontSize = _DEFAULT_FONT_SIZE

_canvasWidth = float(_DEFAULT_CANVAS_SIZE)
_canvasHeight = float(_DEFAULT_CANVAS_SIZE)
_penRadius = None
_penColor = _DEFAULT_PEN_COLOR
_keysTyped: list[str] = []

# Has the window been created?
_windowCreated = False

_surface: Any = None
_background: Any = None

# -----------------------------------------------------------------------
# Begin added by Alan J. Broder
# -----------------------------------------------------------------------

# Keep track of mouse status

# Has the mouse been left-clicked since the last time we checked?
_mousePressed = False

# The position of the mouse as of the most recent mouse click
_mousePos = None

# -----------------------------------------------------------------------
# End added by Alan J. Broder
# -----------------------------------------------------------------------

# -----------------------------------------------------------------------


def _pygameColor(c: Color) -> pygame.Color:
    """Convert c, an object of type color.Color, to an equivalent object of
    type pygame.Color.

    Return the result.

    """
    r = c.getRed()
    g = c.getGreen()
    b = c.getBlue()
    return pygame.Color(r, g, b)


# -----------------------------------------------------------------------

# Private functions to scale and factor X and Y values.


def _scaleX(x: float) -> float:
    assert _xmin is not None and _xmax is not None
    return _canvasWidth * (x - _xmin) / (_xmax - _xmin)


def _scaleY(y: float) -> float:
    assert _ymin is not None and _ymax is not None
    return _canvasHeight * (_ymax - y) / (_ymax - _ymin)


def _factorX(w: float) -> float:
    assert _xmin is not None and _xmax is not None
    return w * _canvasWidth / abs(_xmax - _xmin)


def _factorY(h: float) -> float:
    assert _ymin is not None and _ymax is not None
    return h * _canvasHeight / abs(_ymax - _ymin)


# -----------------------------------------------------------------------
# Begin added by Alan J. Broder
# -----------------------------------------------------------------------


def _userX(x: float) -> float:
    assert _xmin is not None and _xmax is not None
    return _xmin + x * (_xmax - _xmin) / _canvasWidth


def _userY(y: float) -> float:
    assert _ymin is not None and _ymax is not None
    return _ymax - y * (_ymax - _ymin) / _canvasHeight


# -----------------------------------------------------------------------
# End added by Alan J. Broder
# -----------------------------------------------------------------------

# -----------------------------------------------------------------------


def setCanvasSize(w: int = _DEFAULT_CANVAS_SIZE, h: int = _DEFAULT_CANVAS_SIZE) -> None:
    """Set the size of the canvas to w pixels wide and h pixels high.

    Calling this function is optional. If you call it, you must do so
    before calling any drawing function.

    """
    global _background
    global _surface
    global _canvasWidth
    global _canvasHeight
    global _windowCreated

    if _windowCreated:
        raise Exception("The stddraw window already was created")

    if (w < 1) or (h < 1):
        raise Exception("width and height must be positive")

    _canvasWidth = w
    _canvasHeight = h
    _background = pygame.display.set_mode([w, h])
    pygame.display.set_caption("stddraw window (r-click to save)")
    _surface = pygame.Surface((w, h))
    _surface.fill(_pygameColor(WHITE))
    _windowCreated = True


def setXscale(min: float = _DEFAULT_XMIN, max: float = _DEFAULT_XMAX) -> None:
    """Set the x-scale of the canvas such that the minimum x value is min and
    the maximum x value is max."""
    global _xmin
    global _xmax
    min = float(min)
    max = float(max)
    if min >= max:
        raise Exception("min must be less than max")
    size = max - min
    _xmin = min - _BORDER * size
    _xmax = max + _BORDER * size


def setYscale(min: float = _DEFAULT_YMIN, max: float = _DEFAULT_YMAX) -> None:
    """Set the y-scale of the canvas such that the minimum y value is min and
    the maximum y value is max."""
    global _ymin
    global _ymax
    min = float(min)
    max = float(max)
    if min >= max:
        raise Exception("min must be less than max")
    size = max - min
    _ymin = min - _BORDER * size
    _ymax = max + _BORDER * size


def setPenRadius(r: float = _DEFAULT_PEN_RADIUS) -> None:
    """Set the pen radius to r, thus affecting the subsequent drawing of points
    and lines.

    If r is 0.0, then points will be drawn with the minimum possible
    radius and lines with the minimum possible width.

    """
    global _penRadius
    r = float(r)
    if r < 0.0:
        raise Exception("Argument to setPenRadius() must be non-neg")
    _penRadius = r * float(_DEFAULT_CANVAS_SIZE)


def setPenColor(c: Color = _DEFAULT_PEN_COLOR) -> None:
    """Set the pen color to c, where c is an object of class color.Color.

    c defaults to stddraw.BLACK.

    """
    global _penColor
    _penColor = c


def setFontFamily(f: str = _DEFAULT_FONT_FAMILY) -> None:
    """Set the font family to f (e.g. 'Helvetica' or 'Courier')."""
    global _fontFamily
    _fontFamily = f


def setFontSize(s: int = _DEFAULT_FONT_SIZE) -> None:
    """Set the font size to s (e.g. 12 or 16)."""
    global _fontSize
    _fontSize = s


# -----------------------------------------------------------------------


def _makeSureWindowCreated() -> None:
    global _windowCreated
    if not _windowCreated:
        setCanvasSize()
        _windowCreated = True


# -----------------------------------------------------------------------

# Functions to draw shapes, text, and images on the background canvas.


def _pixel(x: float, y: float) -> None:
    """Draw on the background canvas a pixel at (x, y)."""
    _makeSureWindowCreated()
    xs = _scaleX(x)
    xy = _scaleY(y)
    pygame.gfxdraw.pixel(_surface, round(xs), round(xy), _pygameColor(_penColor))


def point(x: float, y: float) -> None:
    """Draw on the background canvas a point at (x, y)."""
    _makeSureWindowCreated()
    x = float(x)
    y = float(y)
    # If the radius is too small, then simply draw a pixel.
    assert _penRadius is not None
    if _penRadius <= 1.0:
        _pixel(x, y)
    else:
        xs = _scaleX(x)
        ys = _scaleY(y)
        pygame.draw.ellipse(
            _surface,
            _pygameColor(_penColor),
            pygame.Rect(xs - _penRadius, ys - _penRadius, _penRadius * 2.0, _penRadius * 2.0),
            0,
        )


def _thickLine(x0: float, y0: float, x1: float, y1: float, r: float) -> None:
    """Draw on the background canvas a line from (x0, y0) to (x1, y1).

    Draw the line with a pen whose radius is r.

    """
    xs0 = _scaleX(x0)
    ys0 = _scaleY(y0)
    xs1 = _scaleX(x1)
    ys1 = _scaleY(y1)
    if (abs(xs0 - xs1) < 1.0) and (abs(ys0 - ys1) < 1.0):
        filledCircle(x0, y0, r)
        return
    xMid = (x0 + x1) / 2
    yMid = (y0 + y1) / 2
    _thickLine(x0, y0, xMid, yMid, r)
    _thickLine(xMid, yMid, x1, y1, r)


def line(x0: float, y0: float, x1: float, y1: float) -> None:
    """Draw on the background canvas a line from (x0, y0) to (x1, y1)."""

    THICK_LINE_CUTOFF = 3  # pixels

    _makeSureWindowCreated()

    x0 = float(x0)
    y0 = float(y0)
    x1 = float(x1)
    y1 = float(y1)

    assert _penRadius is not None
    lineWidth = _penRadius * 2.0
    if lineWidth == 0.0:
        lineWidth = 1.0
    if lineWidth < THICK_LINE_CUTOFF:
        x0s = _scaleX(x0)
        y0s = _scaleY(y0)
        x1s = _scaleX(x1)
        y1s = _scaleY(y1)
        pygame.draw.line(
            _surface,
            _pygameColor(_penColor),
            (x0s, y0s),
            (x1s, y1s),
            round(lineWidth),
        )
    else:
        _thickLine(x0, y0, x1, y1, _penRadius / _DEFAULT_CANVAS_SIZE)


def circle(x: float, y: float, r: float) -> None:
    """Draw on the background canvas a circle of radius r centered on (x,
    y)."""
    _makeSureWindowCreated()
    x = float(x)
    y = float(y)
    r = float(r)
    ws = _factorX(2.0 * r)
    hs = _factorY(2.0 * r)
    # If the radius is too small, then simply draw a pixel.
    if (ws <= 1.0) and (hs <= 1.0):
        _pixel(x, y)
    else:
        xs = _scaleX(x)
        ys = _scaleY(y)
        assert _penRadius is not None
        pygame.draw.ellipse(
            _surface,
            _pygameColor(_penColor),
            pygame.Rect(xs - ws / 2.0, ys - hs / 2.0, ws, hs),
            round(_penRadius),
        )


def filledCircle(x: float, y: float, r: float) -> None:
    """Draw on the background canvas a filled circle of radius r centered on
    (x, y)."""
    _makeSureWindowCreated()
    x = float(x)
    y = float(y)
    r = float(r)
    ws = _factorX(2.0 * r)
    hs = _factorY(2.0 * r)
    # If the radius is too small, then simply draw a pixel.
    if (ws <= 1.0) and (hs <= 1.0):
        _pixel(x, y)
    else:
        xs = _scaleX(x)
        ys = _scaleY(y)
        pygame.draw.ellipse(
            _surface,
            _pygameColor(_penColor),
            pygame.Rect(xs - ws / 2.0, ys - hs / 2.0, ws, hs),
            0,
        )


def rectangle(x: float, y: float, w: float, h: float) -> None:
    """Draw on the background canvas a rectangle of width w and height h whose
    lower left point is (x, y)."""
    _makeSureWindowCreated()
    x = float(x)
    y = float(y)
    w = float(w)
    h = float(h)
    ws = _factorX(w)
    hs = _factorY(h)
    # If the rectangle is too small, then simply draw a pixel.
    if (ws <= 1.0) and (hs <= 1.0):
        _pixel(x, y)
    else:
        xs = _scaleX(x)
        ys = _scaleY(y)
        assert _penRadius is not None
        pygame.draw.rect(
            _surface,
            _pygameColor(_penColor),
            pygame.Rect(xs, ys - hs, ws, hs),
            round(_penRadius),
        )


def filledRectangle(x: float, y: float, w: float, h: float) -> None:
    """Draw on the background canvas a filled rectangle of width w and height h
    whose lower left point is (x, y)."""
    _makeSureWindowCreated()
    x = float(x)
    y = float(y)
    w = float(w)
    h = float(h)
    ws = _factorX(w)
    hs = _factorY(h)
    # If the rectangle is too small, then simply draw a pixel.
    if (ws <= 1.0) and (hs <= 1.0):
        _pixel(x, y)
    else:
        xs = _scaleX(x)
        ys = _scaleY(y)
        pygame.draw.rect(_surface, _pygameColor(_penColor), pygame.Rect(xs, ys - hs, ws, hs), 0)


def square(x: float, y: float, r: float) -> None:
    """Draw on the background canvas a square whose sides are of length 2r,
    centered on (x, y)."""
    _makeSureWindowCreated()
    rectangle(x - r, y - r, 2.0 * r, 2.0 * r)


def filledSquare(x: float, y: float, r: float) -> None:
    """Draw on the background canvas a filled square whose sides are of length
    2r, centered on (x, y)."""
    _makeSureWindowCreated()
    filledRectangle(x - r, y - r, 2.0 * r, 2.0 * r)


def polygon(x: Sequence[float], y: Sequence[float]) -> None:
    """Draw on the background canvas a polygon with coordinates (x[i],
    y[i])."""
    _makeSureWindowCreated()
    # Scale X and Y values.
    xScaled = []
    for xi in x:
        xScaled.append(_scaleX(float(xi)))
    yScaled = []
    for yi in y:
        yScaled.append(_scaleY(float(yi)))
    points = []
    for i in range(len(x)):
        points.append((xScaled[i], yScaled[i]))
    points.append((xScaled[0], yScaled[0]))
    assert _penRadius is not None
    pygame.draw.polygon(_surface, _pygameColor(_penColor), points, round(_penRadius))


def filledPolygon(x: Sequence[float], y: Sequence[float]) -> None:
    """Draw on the background canvas a filled polygon with coordinates (x[i],
    y[i])."""
    _makeSureWindowCreated()
    # Scale X and Y values.
    xScaled = []
    for xi in x:
        xScaled.append(_scaleX(float(xi)))
    yScaled = []
    for yi in y:
        yScaled.append(_scaleY(float(yi)))
    points = []
    for i in range(len(x)):
        points.append((xScaled[i], yScaled[i]))
    points.append((xScaled[0], yScaled[0]))
    pygame.draw.polygon(_surface, _pygameColor(_penColor), points, 0)


def text(x: float, y: float, s: str) -> None:
    """Draw string s on the background canvas centered at (x, y)."""
    _makeSureWindowCreated()
    x = float(x)
    y = float(y)
    xs = _scaleX(x)
    ys = _scaleY(y)
    font = pygame.font.SysFont(_fontFamily, _fontSize)
    text = font.render(s, True, _pygameColor(_penColor))
    textpos = text.get_rect(center=(xs, ys))
    _surface.blit(text, textpos)


def picture(pic: Any, x: float | None = None, y: float | None = None) -> None:
    """Draw pic on the background canvas centered at (x, y).

    pic is an object of class picture.Picture. x and y default to the
    midpoint of the background canvas.

    """
    _makeSureWindowCreated()
    # By default, draw pic at the middle of the surface.
    if x is None:
        assert _xmax is not None and _xmin is not None
        x = (_xmax + _xmin) / 2.0
    if y is None:
        assert _ymax is not None and _ymin is not None
        y = (_ymax + _ymin) / 2.0
    x = float(x)
    y = float(y)
    xs = _scaleX(x)
    ys = _scaleY(y)
    ws = pic.width()
    hs = pic.height()
    picSurface = pic._surface  # violates encapsulation
    _surface.blit(picSurface, [xs - ws / 2.0, ys - hs / 2.0, ws, hs])


def clear(c: Color = WHITE) -> None:
    """Clear the background canvas to color c, where c is an object of class
    color.Color.

    c defaults to stddraw.WHITE.

    """
    _makeSureWindowCreated()
    _surface.fill(_pygameColor(c))


def save(f: str) -> None:
    """Save the window canvas to file f."""
    _makeSureWindowCreated()

    pygame.image.save(_surface, f)


# -----------------------------------------------------------------------


def _show() -> None:
    """Copy the background canvas to the window canvas."""
    _background.blit(_surface, (0, 0))
    pygame.display.flip()
    _checkForEvents()


def _showAndWaitForever() -> None:
    """Copy the background canvas to the window canvas.

    Then wait forever, that is, until the user closes the stddraw
    window.

    """
    _makeSureWindowCreated()
    _show()
    QUANTUM = 0.1
    while True:
        time.sleep(QUANTUM)
        _checkForEvents()


def show(msec: float = float("inf")) -> None:
    """Copy the background canvas to the window canvas, and then wait for msec
    milliseconds.

    msec defaults to infinity.

    """
    if msec == float("inf"):
        _showAndWaitForever()

    _makeSureWindowCreated()
    _show()
    _checkForEvents()

    # Sleep for the required time, but check for events every
    # QUANTUM seconds.
    QUANTUM = 0.1
    sec = msec / 1000.0
    if sec < QUANTUM:
        time.sleep(sec)
        return
    secondsWaited = 0.0
    while secondsWaited < sec:
        time.sleep(QUANTUM)
        secondsWaited += QUANTUM
        _checkForEvents()


# -----------------------------------------------------------------------


def _saveToFile() -> None:
    """Display a dialog box that asks the user for a file name.

    Save the drawing to the specified file.  Display a confirmation
    dialog box if successful, and an error dialog box otherwise.  The
    dialog boxes are displayed using Tkinter, which (on some computers)
    is incompatible with Pygame. So the dialog boxes must be displayed
    from child processes.

    """
    import subprocess

    _makeSureWindowCreated()

    stddrawPath = os.path.realpath(__file__)

    childProcess = subprocess.Popen(
        [sys.executable, stddrawPath, "getFileName"], stdout=subprocess.PIPE
    )
    so, _ = childProcess.communicate()
    fileName = so.decode("utf-8").strip()

    if fileName == "":
        return

    if not fileName.endswith((".jpg", ".png")):
        childProcess = subprocess.Popen(
            [
                sys.executable,
                stddrawPath,
                "reportFileSaveError",
                'File name must end with ".jpg" or ".png".',
            ]
        )
        return

    try:
        save(fileName)
        childProcess = subprocess.Popen([sys.executable, stddrawPath, "confirmFileSave"])
    except pygame.error as e:
        childProcess = subprocess.Popen(
            [sys.executable, stddrawPath, "reportFileSaveError", str(e)]
        )


def _checkForEvents() -> None:
    """Check if any new event has occured (such as a key typed or button
    pressed).

    If a key has been typed, then put that key in a queue.

    """
    global _keysTyped

    # -------------------------------------------------------------------
    # Begin added by Alan J. Broder
    # -------------------------------------------------------------------
    global _mousePos
    global _mousePressed
    # -------------------------------------------------------------------
    # End added by Alan J. Broder
    # -------------------------------------------------------------------

    _makeSureWindowCreated()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()
        elif event.type == pygame.KEYDOWN:
            _keysTyped = [event.unicode, *_keysTyped]
        elif (event.type == pygame.MOUSEBUTTONUP) and (event.button == 3):
            _saveToFile()

        # ---------------------------------------------------------------
        # Begin added by Alan J. Broder
        # ---------------------------------------------------------------
        # Every time the mouse button is pressed, remember
        # the mouse position as of that press.
        elif (event.type == pygame.MOUSEBUTTONDOWN) and (event.button == 1):
            _mousePressed = True
            _mousePos = event.pos
        # ---------------------------------------------------------------
        # End added by Alan J. Broder
        # ---------------------------------------------------------------


# -----------------------------------------------------------------------

# Functions for retrieving keys


def hasNextKeyTyped() -> bool:
    """Return True if the queue of keys the user typed is not empty.

    Otherwise return False.

    """
    return _keysTyped != []


def nextKeyTyped() -> str:
    """Remove the first key from the queue of keys that the the user typed, and
    return that key."""
    return _keysTyped.pop()


# -----------------------------------------------------------------------
# Begin added by Alan J. Broder
# -----------------------------------------------------------------------

# Functions for dealing with mouse clicks


def mousePressed() -> bool:
    """Return True if the mouse has been left-clicked since the last time
    mousePressed was called, and False otherwise."""
    global _mousePressed
    if _mousePressed:
        _mousePressed = False
        return True
    return False


def mouseX() -> float:
    """Return the x coordinate in user space of the location at which the mouse
    was most recently left-clicked.

    If a left-click hasn't happened yet, raise an exception, since
    mouseX() shouldn't be called until mousePressed() returns True.

    """
    if _mousePos:
        return _userX(_mousePos[0])
    raise Exception("Can't determine mouse position if a click hasn't happened")


def mouseY() -> float:
    """Return the y coordinate in user space of the location at which the mouse
    was most recently left-clicked.

    If a left-click hasn't happened yet, raise an exception, since
    mouseY() shouldn't be called until mousePressed() returns True.

    """
    if _mousePos:
        return _userY(_mousePos[1])
    raise Exception("Can't determine mouse position if a click hasn't happened")


# -----------------------------------------------------------------------
# End added by Alan J. Broder
# -----------------------------------------------------------------------

# -----------------------------------------------------------------------

# Initialize the x scale, the y scale, and the pen radius.

setXscale()
setYscale()
setPenRadius()
pygame.font.init()

# -----------------------------------------------------------------------

# Functions for displaying Tkinter dialog boxes in child processes.


def _getFileName() -> None:
    """Display a dialog box that asks the user for a file name."""
    from tkinter import Tk, filedialog

    root = Tk()
    root.withdraw()
    reply = filedialog.asksaveasfilename(initialdir=".")
    if isinstance(reply, str):
        sys.stdout.write(reply)
    sys.stdout.flush()
    sys.exit()


def _confirmFileSave() -> None:
    """Display a dialog box that confirms a file save operation."""
    from tkinter import Tk, messagebox

    root = Tk()
    root.withdraw()
    messagebox.showinfo(
        title="File Save Confirmation", message="The drawing was saved to the file."
    )
    sys.exit()


def _reportFileSaveError(msg: str) -> None:
    """Display a dialog box that reports a msg.

    msg is a string which describes an error in a file save operation.

    """
    from tkinter import Tk, messagebox

    root = Tk()
    root.withdraw()
    messagebox.showerror(title="File Save Error", message=msg)
    sys.exit()


# -----------------------------------------------------------------------


def _regressionTest() -> None:
    """Perform regression testing."""

    clear()

    setPenRadius(0.5)
    setPenColor(ORANGE)
    point(0.5, 0.5)
    show(0.0)

    setPenRadius(0.25)
    setPenColor(BLUE)
    point(0.5, 0.5)
    show(0.0)

    setPenRadius(0.02)
    setPenColor(RED)
    point(0.25, 0.25)
    show(0.0)

    setPenRadius(0.01)
    setPenColor(GREEN)
    point(0.25, 0.25)
    show(0.0)

    setPenRadius(0)
    setPenColor(BLACK)
    point(0.25, 0.25)
    show(0.0)

    setPenRadius(0.1)
    setPenColor(RED)
    point(0.75, 0.75)
    show(0.0)

    setPenRadius(0)
    setPenColor(CYAN)
    for i in range(0, 100):
        point(i / 512.0, 0.5)
        point(0.5, i / 512.0)
    show(0.0)

    setPenRadius(0)
    setPenColor(MAGENTA)
    line(0.1, 0.1, 0.3, 0.3)
    line(0.1, 0.2, 0.3, 0.2)
    line(0.2, 0.1, 0.2, 0.3)
    show(0.0)

    setPenRadius(0.05)
    setPenColor(MAGENTA)
    line(0.7, 0.5, 0.8, 0.9)
    show(0.0)

    setPenRadius(0.01)
    setPenColor(YELLOW)
    circle(0.75, 0.25, 0.2)
    show(0.0)

    setPenRadius(0.01)
    setPenColor(YELLOW)
    filledCircle(0.75, 0.25, 0.1)
    show(0.0)

    setPenRadius(0.01)
    setPenColor(PINK)
    rectangle(0.25, 0.75, 0.1, 0.2)
    show(0.0)

    setPenRadius(0.01)
    setPenColor(PINK)
    filledRectangle(0.25, 0.75, 0.05, 0.1)
    show(0.0)

    setPenRadius(0.01)
    setPenColor(DARK_RED)
    square(0.5, 0.5, 0.1)
    show(0.0)

    setPenRadius(0.01)
    setPenColor(DARK_RED)
    filledSquare(0.5, 0.5, 0.05)
    show(0.0)

    setPenRadius(0.01)
    setPenColor(DARK_BLUE)
    polygon([0.4, 0.5, 0.6], [0.7, 0.8, 0.7])
    show(0.0)

    setPenRadius(0.01)
    setPenColor(DARK_GREEN)
    setFontSize(24)
    text(0.2, 0.4, "hello, world")
    show(0.0)

    # import picture as p
    # pic = p.Picture('saveIcon.png')
    # picture(pic, .5, .85)
    # show(0.0)

    # Test handling of mouse and keyboard events.
    setPenColor(BLACK)
    from itu.algs4.stdlib import stdio

    stdio.writeln("Left click with the mouse or type a key")
    while True:
        if mousePressed():
            filledCircle(mouseX(), mouseY(), 0.02)
        if hasNextKeyTyped():
            stdio.write(nextKeyTyped())
        show(0.0)


# -----------------------------------------------------------------------


def _main() -> None:
    """Dispatch to a function that does regression testing, or to a dialog-box-
    handling function."""
    import sys

    if len(sys.argv) == 1:
        _regressionTest()
    elif sys.argv[1] == "getFileName":
        _getFileName()
    elif sys.argv[1] == "confirmFileSave":
        _confirmFileSave()
    elif sys.argv[1] == "reportFileSaveError":
        _reportFileSaveError(sys.argv[2])


if __name__ == "__main__":
    _main()
