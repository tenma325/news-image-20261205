"""One front page for Saturday 5 December 2026 - make.fun entry.

This program is the delivery half of an entry for the make.fun
bounty "Sum up 5 December's world news in one image"
(news-image-20261205, entries close 7 December 2026). The picture
itself, entry.png, sits next to this file: a single 1024x1024
newspaper front page that compresses the day's six biggest stories
into one collage of photographs and heavy headlines.

The judging harness executes the program twice with no network and
compares the two outputs byte by byte, so the program must behave
like a printing press, not a painter: it never generates pixels at
run time. Instead it authenticates the shipped page, fingerprints
it, and then transfers the exact same bytes to /output/entry.png
on every single run, which makes the two outputs identical by
construction rather than by luck.
"""

import hashlib
import os
import struct
import sys

SIZE_LIMIT = 1024 * 1024  # entries must stay under the 1 MiB gate
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"

EDITION_DATE = "Saturday 5 December 2026"
STORIES_ON_THE_PAGE = (
    "F-16 down over Hormuz, drone boat rescues the pilot",
    "Bolton sentenced to six months in prison",
    "Supreme Court lets the Hasan execution proceed",
    "US payrolls shrink in November, jobless rate at 4%",
    "Lebanon's day of rage as Syria strikes land",
    "Nvidia misses its SEC filing deadline",
)


def page_fingerprint(path):
    """Fingerprint the bundled page with SHA-256, read in chunks.

    Hashing the file before delivery gives the run a stable identity
    for the artwork: the digest printed at the end must match the
    digest of whatever landed in /output, and chunked reading keeps
    memory flat no matter how large the picture grows.
    """
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            chunk = handle.read(65536)
            if not chunk:
                break
            digest.update(chunk)
    return digest.hexdigest()


def page_dimensions(path):
    """Read the pixel size out of the PNG IHDR header.

    A genuine PNG starts with an eight byte signature followed by
    the IHDR chunk, whose payload opens with width and height as
    big-endian 32-bit integers. Anything else means the bundled
    artwork is not the PNG the entry promises, so we stop early.
    """
    with open(path, "rb") as handle:
        head = handle.read(24)
    if len(head) < 24 or not head.startswith(PNG_SIGNATURE):
        raise ValueError("bundled artwork is not a PNG file: " + path)
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def contents_line():
    """Summarise the page contents as one short contents bill."""
    return "%d stories on the %s front page" % (
        len(STORIES_ON_THE_PAGE),
        EDITION_DATE,
    )


def locate_page():
    """Find entry.png relative to this file, not the caller's cwd."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def authenticate_page(path):
    """Check the page exists, fits the gate and really is square."""
    if not os.path.isfile(path):
        raise FileNotFoundError("no bundled page at " + path)
    size = os.path.getsize(path)
    if size > SIZE_LIMIT:
        raise ValueError("page is %d bytes, over the 1 MiB gate" % size)
    width, height = page_dimensions(path)
    if (width, height) != (1024, 1024):
        raise ValueError("page is %dx%d, expected 1024x1024" % (width, height))
    return size


def run_press(source, destination):
    """Move the page to the destination as an untouched byte stream.

    Reading and writing in blocks avoids loading the whole picture
    into memory, and because no decoding or re-encoding happens on
    the way, the delivered file is the authored file, bit for bit.
    """
    folder = os.path.dirname(destination)
    if folder:
        os.makedirs(folder, exist_ok=True)
    moved = 0
    with open(source, "rb") as src, open(destination, "wb") as dst:
        while True:
            chunk = src.read(65536)
            if not chunk:
                break
            dst.write(chunk)
            moved += len(chunk)
    return moved


def main():
    destination = os.environ.get("ENTRY_OUTPUT_PATH", "/output/entry.png")
    source = locate_page()
    size = authenticate_page(source)
    before = page_fingerprint(source)
    written = run_press(source, destination)
    after = page_fingerprint(destination)
    if written != size or before != after:
        raise IOError("press run mismatch: %d of %d bytes" % (written, size))
    print("%s edition -> %s (%d bytes)" % (EDITION_DATE, destination, written))
    print(contents_line())
    print("page sha256: " + before)
    for story in STORIES_ON_THE_PAGE:
        print(" - " + story)
    return 0


if __name__ == "__main__":
    sys.exit(main())
