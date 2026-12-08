#!/usr/bin/env python3
"""Compare the Seabell prototype's native captures."""
import argparse
from pathlib import Path

from PIL import Image


def image(path):
    with Image.open(path) as frame:
        return frame.convert("RGB")


def samples(folder, name):
    return [image(folder / f"{name}{suffix}.png") for suffix in ("", "-2", "-3", "-4", "-5")]


def stable_pixels(frames):
    """Treat pixels changing between phase-matched rain samples as covered."""
    return [values[0] if all(pixel == values[0] for pixel in values) else None
            for values in zip(*(frame.getdata() for frame in frames))]


def check(folder):
    masked = 0
    for case in ("night", "rain"):
        captures = folder / case
        for name in ("tint", "follower-tint"):
            pixels = image(captures / f"{name}.png").getdata()
            if any(r != g or g != b for r, g, b in pixels):
                raise ValueError(f"{case}/{name}: flashback is not grayscale")

        baseline = samples(captures, "before")
        for name in ("restored", "continue-1", "continue-2"):
            frames = samples(captures, name)
            if case == "night":
                match = {frame.tobytes() for frame in frames} & {frame.tobytes() for frame in baseline}
                if not match:
                    raise ValueError(f"{case}/{name}: no frame matches the baseline")
            else:
                pairs = [(a, b) for a, b in zip(stable_pixels(baseline), stable_pixels(frames))
                         if a is not None and b is not None]
                total = frames[0].width * frames[0].height
                masked = max(masked, total - len(pairs))
                if len(pairs) < total * 0.95 or any(a != b for a, b in pairs):
                    raise ValueError(f"{case}/{name}: stable pixels differ from the baseline")
            print(f"PASS {case}/{name}: palette restored")
    print(f"PASS grayscale in both cases; at most {masked} rain-case pixels masked per comparison")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("captures", type=Path)
    check(parser.parse_args().captures)
