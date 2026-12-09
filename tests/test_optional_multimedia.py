import os
import tempfile
import unittest
from importlib.util import find_spec
from pathlib import Path
from unittest.mock import patch

from itu.algs4.stdlib import stdstats


class TestStatistics(unittest.TestCase):
    def test_numeric_statistics_without_pygame(self) -> None:
        with patch.dict("sys.modules", {"pygame": None}):
            self.assertEqual(stdstats.mean([2, 4, 6]), 4)
            self.assertEqual(stdstats.stddev([2, 4, 6]), 2)


@unittest.skipUnless(find_spec("pygame"), "requires a multimedia extra")
class TestMultimedia(unittest.TestCase):
    def test_draw_and_read_picture(self) -> None:
        with patch.dict(os.environ, SDL_VIDEODRIVER="dummy"), tempfile.TemporaryDirectory() as tmp:
            from itu.algs4.stdlib import stddraw
            from itu.algs4.stdlib.picture import Picture

            path = str(Path(tmp) / "drawing.png")
            stddraw.clear(stddraw.RED)
            stddraw.save(path)
            pixel = Picture(path).get(0, 0)
            self.assertEqual((pixel.getRed(), pixel.getGreen(), pixel.getBlue()), (255, 0, 0))

    def test_wav_round_trip(self) -> None:
        with patch.dict(os.environ, SDL_AUDIODRIVER="dummy"), tempfile.TemporaryDirectory() as tmp:
            from itu.algs4.stdlib import stdaudio

            path = str(Path(tmp) / "samples")
            samples = [0.0, 1.0, -1.0]
            stdaudio.save(path, samples)
            self.assertEqual(stdaudio.read(path), samples)
