#!/usr/bin/env python3
"""The World in One Day - Saturday 28 November 2026 (news-image-20261128).

This repository's entry is a single drawn front page, entry.png, holding the
whole of Saturday 28 November 2026: three hero stories, thirteen pictured
panels, a dot-matrix world map whose numbered pins match the pictured
stories, twenty-five numbered briefs, a UTC timeline and a date check -
forty-one stories in all, listed below in the order they appear on the page.

Running this program validates the bundled page (PNG or JPEG magic, at most
1 MiB, as the competition requires) and copies it, byte for byte, to
entry.png inside the output directory, so the grader's two runs produce
exactly the same bytes. Only the Python standard library is used, and
nothing here touches the network.
"""

import hashlib
import os
import shutil
import sys

PAGE_DATE = "Saturday 28 November 2026"
SIZE_LIMIT = 1_048_576  # the competition caps the image at 1 MiB
PNG_HEAD = b"\x89PNG\r\n\x1a\n"
JPEG_HEAD = b"\xff\xd8\xff"

# The page's forty-one stories, in page order: heroes, pictured, briefs.
STORIES = [
    "Blast beside a school in Kunar kills 10",
    "Taiwan votes: the DPP holds its cities",
    "Victoria flips after 12 years of Labor",
    "A record night: 1,246 drones over Ukraine",
    "Missile intercepted over the Gulf of Oman",
    "MSF mourns staff killed in Gaza",
    "Magnitude 5.0 quake rattles Los Angeles",
    "Regulators seize a US bank",
    "Black Friday online sales top $13.1bn",
    "First Ebola vaccine shots given in Congo",
    "Junta air strikes reported in Myanmar",
    "Kuwait reports a drone claim",
    "Protests fill the streets of Tirana",
    "Winter storm snarls holiday travel",
    "Falklands talks reopen in London",
    "Black Sea truce holds another day",
    "Taipei - Referendum backs restarting nuclear power",
    "Melbourne - Victoria's new premier to be sworn in Monday",
    "Kunar - Funerals held for the school blast victims",
    "Kyiv - Power crews repair grids after the drone night",
    "Hormuz - Tanker traffic normal through the strait",
    "Los Angeles - Aftershocks follow the M5.0 quake",
    "New York - Seized bank's branches reopen under new owner",
    "Goma - Ebola ring vaccination expands to contacts",
    "Yangon - Monitors count casualties from junta strikes",
    "Tirana - Opposition vows more protests next week",
    "Chicago - Storm delays ripple across US hubs",
    "London - Falklands round ends without incident",
    "Tokyo - Asia markets steady after the US holiday",
    "Berlin - EU ministers meet on air-defence gaps",
    "Nairobi - Kenya launches new drought-relief appeal",
    "Mexico City - Mexico marks small-business Saturday",
    "New Delhi - India's winter session agenda set",
    "Wellington - Nicholls and Phillips pile on runs vs India",
    "Geneva - UN urges protection for aid workers",
    "Riyadh - Saudi defences on alert after interception",
    "Warsaw - Poland scrambles jets as drones cross west",
    "Seoul - Korea counts record early-voting turnout",
    "Lagos - Nigeria fuel prices ease at the pumps",
    "Toronto - Canada's retailers join the sales weekend",
    "Space - Crewed station rotation readied for December",
]


def artwork_path() -> str:
    """The bundled page sits beside this program in the repository."""
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")


def read_checked_page() -> bytes:
    """Load entry.png, refusing anything that breaks the competition rules."""
    path = artwork_path()
    if not os.path.isfile(path):
        sys.exit(f"missing artwork: {path}")
    with open(path, "rb") as handle:
        blob = handle.read()
    if not (blob.startswith(PNG_HEAD) or blob.startswith(JPEG_HEAD)):
        sys.exit("entry.png is neither a PNG nor a JPEG image")
    if len(blob) > SIZE_LIMIT:
        sys.exit(f"entry.png is {len(blob)} bytes; the limit is {SIZE_LIMIT}")
    return blob


def output_target() -> str:
    """Graders name the directory with MAKEFUN_OUTPUT_DIR, else /output."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.png")


def main() -> int:
    blob = read_checked_page()
    target = output_target()
    with open(target, "wb") as handle:
        handle.write(blob)
    # Hash after writing, so the printed digest describes the shipped bytes.
    digest = hashlib.sha256(blob).hexdigest()
    print(f"THE COVER EDITION - {PAGE_DATE}")
    for number, headline in enumerate(STORIES, start=1):
        print(f"{number:>2}. {headline}")
    print(f"{len(STORIES)} stories, one image, {len(blob)} bytes")
    print(f"sha256 {digest}")
    print(f"wrote {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
