# code based on https://introcs.cs.princeton.edu/python/code/stdlib-python.zip
# as downloaded in dec 2017

"""stdaudio.py.

The stdaudio module defines functions related to audio.

"""

# -----------------------------------------------------------------------

import array
import sys
from typing import Any

try:
    import pygame
except ModuleNotFoundError as exc:
    if exc.name == "pygame":
        exc.add_note('Install the audio extra with uv add "itu.algs4[audio]".')
    raise

from itu.algs4.stdlib import stdio as stdio

# -----------------------------------------------------------------------

_SAMPLES_PER_SECOND: int = 44100
_SAMPLE_SIZE: int = -16
_CHANNEL_COUNT: int = 1
_AUDIO_BUFFER_SIZE: int = 1024
_CHECK_RATE: int = 44100

_myBuffer: list[float] = []
_MY_BUFFER_MAX_LENGTH: int = 4096


def wait() -> None:
    """Wait for the sound queue to become empty.

    Informally, wait for the currently playing sound to finish.

    """

    # Can have at most one sound in the queue.  So must wait for the
    # queue to become empty before adding a new sound to the queue.

    clock = pygame.time.Clock()
    while _channel.get_queue() is not None:
        # while pygame.mixer.get_busy():
        clock.tick(_CHECK_RATE)


def playSample(s: float) -> None:
    """Play sound sample s."""
    global _myBuffer
    _myBuffer.append(s)
    if len(_myBuffer) > _MY_BUFFER_MAX_LENGTH:
        temp = [int(sample * float(0x7FFF)) for sample in _myBuffer]
        raw = array.array("h", temp).tobytes()
        sound = pygame.mixer.Sound(buffer=raw)
        wait()
        _channel.queue(sound)
        _myBuffer = []


def playSamples(a: list[Any]) -> None:
    """Play all sound samples in array a."""
    for sample in a:
        playSample(sample)


def playArray(a: list[Any]) -> None:
    """This function is deprecated.

    It has the same behavior as stdaudio.playSamples(). Please call
    stdaudio.playSamples() instead.

    """
    playSamples(a)


def playFile(f: str) -> None:
    """Play all sound samples in the file whose name is f.wav."""
    a = read(f)
    playSamples(a)
    # sound = pygame.mixer.Sound(fileName)
    # samples = pygame.sndarray.samples(sound)
    # wait()
    # sound.play()


def save(f: str, a: list[Any]) -> None:
    """Save all samples in array a to the WAVE file whose name is f.wav."""

    # Saving to a WAV file isn't handled by PyGame, so use the
    # standard "wave" module instead.

    import wave

    fileName: str = f + ".wav"
    temp = [int(sample * float(0x7FFF)) for sample in a]
    raw = array.array("h", temp).tobytes()
    file = wave.open(fileName, "w")
    file.setnchannels(_CHANNEL_COUNT)
    file.setsampwidth(2)
    file.setframerate(_SAMPLES_PER_SECOND)
    file.setnframes(len(temp))
    file.setcomptype("NONE", "descrip")
    file.writeframes(raw)
    file.close()


def read(f: str) -> list[Any]:
    """Read all samples from the WAVE file whose names is f.wav.

    Store the samples in an array, and return the array.

    """
    fileName: str = f + ".wav"
    sound = pygame.mixer.Sound(fileName)
    samples = array.array("h", sound.get_raw())
    return [sample / 0x7FFF for sample in samples]


# Initialize PyGame to handle audio.
try:
    pygame.mixer.init(_SAMPLES_PER_SECOND, _SAMPLE_SIZE, _CHANNEL_COUNT, _AUDIO_BUFFER_SIZE)
    _channel = pygame.mixer.Channel(0)
except pygame.error:
    stdio.writeln("Could not initialize PyGame")
    sys.exit(1)

# -----------------------------------------------------------------------


def _createTextAudioFile() -> None:
    """For testing.

    Create a text audio file.

    """
    notes: list[int | float] = [
        7,
        0.270,
        5,
        0.090,
        3,
        0.180,
        5,
        0.180,
        7,
        0.180,
        6,
        0.180,
        7,
        0.180,
        3,
        0.180,
        5,
        0.180,
        5,
        0.180,
        5,
        0.180,
        5,
        0.900,
        5,
        0.325,
        3,
        0.125,
        2,
        0.180,
        3,
        0.180,
        5,
        0.180,
        4,
        0.180,
        5,
        0.180,
        2,
        0.180,
        3,
        0.180,
        3,
        0.180,
        3,
        0.180,
        3,
        0.900,
    ]

    from itu.algs4.stdlib import outstream

    outStream = outstream.OutStream("looney.txt")
    for note in notes:
        outStream.writeln(note)


def _main() -> None:
    """For testing."""
    import math
    import os

    from itu.algs4.stdlib import instream, stdio

    _createTextAudioFile()

    stdio.writeln("Creating and playing in small chunks...")
    sps = _SAMPLES_PER_SECOND
    inStream = instream.InStream("looney.txt")
    while not inStream.isEmpty():
        pitch = inStream.readInt()
        duration = inStream.readFloat()
        hz = 440 * math.pow(2, pitch / 12.0)
        N = int(sps * duration)
        notes = []
        for i in range(N + 1):
            notes.append(math.sin(2 * math.pi * i * hz / sps))
        playSamples(notes)
    wait()

    stdio.writeln("Creating and playing in one large chunk...")
    sps = _SAMPLES_PER_SECOND
    notes = []
    inStream = instream.InStream("looney.txt")
    while not inStream.isEmpty():
        pitch = inStream.readInt()
        duration = inStream.readFloat()
        hz = 440 * math.pow(2, pitch / 12.0)
        N = int(sps * duration)
        for i in range(N + 1):
            notes.append(math.sin(2 * math.pi * i * hz / sps))
    playSamples(notes)
    wait()

    stdio.writeln("Saving...")
    save("looney", notes)

    stdio.writeln("Reading...")
    notes = read("looney")

    stdio.writeln("Playing an array...")
    playSamples(notes)
    wait()

    stdio.writeln("Playing a file...")
    playFile("looney")
    wait()

    os.remove("looney.wav")
    os.remove("looney.txt")


if __name__ == "__main__":
    _main()
