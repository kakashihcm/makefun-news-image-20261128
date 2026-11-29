#!/usr/bin/env python3
"""Render the front page for Saturday, 28 November 2026.

A single 1024x1024 newspaper page: masthead, dateline, six numbered
stories in a two-by-three grid, footer. Pillow only; no network access;
running it twice produces the same PNG bytes.
"""

import os

import PIL.Image
import PIL.ImageDraw
import PIL.ImageFont

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

SIZE = (1024, 1024)
BACKGROUND = (247, 244, 236)
TEXT = (18, 18, 18)
MUTED = (74, 74, 74)
CRIMSON = (146, 28, 28)
DIVIDER = (198, 193, 182)

FONT_FOLDER = "/usr/share/fonts/truetype/dejavu/"

TITLE_FONT = PIL.ImageFont.truetype(FONT_FOLDER + "DejaVuSerif-Bold.ttf", 84)
DATE_FONT = PIL.ImageFont.truetype(FONT_FOLDER + "DejaVuSans-Bold.ttf", 28)
TAG_FONT = PIL.ImageFont.truetype(FONT_FOLDER + "DejaVuSans-Bold.ttf", 18)
TITLE2_FONT = PIL.ImageFont.truetype(FONT_FOLDER + "DejaVuSans-Bold.ttf", 26)
DECK_FONT = PIL.ImageFont.truetype(FONT_FOLDER + "DejaVuSans.ttf", 19)
FOOT_FONT = PIL.ImageFont.truetype(FONT_FOLDER + "DejaVuSans.ttf", 17)

DAY = "SATURDAY, 28 NOVEMBER 2026"

STORIES = [
    {
        "place": "1 · AFGHANISTAN",
        "title": "Blast beside a school in Kunar kills 7, injures about 100",
        "deck": "An explosion at a depot storing mining explosives next "
        "to a middle school in Asadabad; officials blame negligence.",
    },
    {
        "place": "2 · MYANMAR",
        "title": "Airstrikes kill dozens, about 20 dead at a wedding",
        "deck": "The military bombs targets across Shan State over "
        "several days; a wedding venue is among the places hit.",
    },
    {
        "place": "3 · TAIWAN",
        "title": "Taiwan votes as China sends 33 warplanes around the island",
        "deck": "Voters choose mayors and county chiefs and decide a "
        "referendum on restarting nuclear power.",
    },
    {
        "place": "4 · SAUDI ARABIA",
        "title": "Saudi defences intercept Houthi missile aimed at Riyadh",
        "deck": "The cruise missile is the third weapon type fired at "
        "the kingdom in 72 hours, the Saudi-led coalition says.",
    },
    {
        "place": "5 · KENYA",
        "title": "Cult leader guilty of manslaughter of 123 followers",
        "deck": "Paul Mackenzie told followers in Shakahola forest to "
        "fast to death; a court in Mombasa convicts him.",
    },
    {
        "place": "6 · AUSTRALIA",
        "title": "Conservatives win landslide in Victoria, ending 12 years of Labor",
        "deck": "The Liberal–National coalition takes a majority; Jess "
        "Wilson, 36, is set to become premier.",
    },
]


def split_to_width(text, font, width_px):
    """Break text into lines that fit inside width_px pixels."""
    result = []
    for block in text.split("\n"):
        pending = ""
        for token in block.split():
            joined = (pending + " " + token).strip()
            if font.getlength(joined) <= width_px:
                pending = joined
            else:
                if pending:
                    result.append(pending)
                pending = token
        if pending:
            result.append(pending)
    return result


def centered(draw, text, font, top, fill):
    """Draw one line centred horizontally at the given height."""
    width = draw.textlength(text, font=font)
    draw.text(((SIZE[0] - width) / 2, top), text, font=font, fill=fill)


def story_block(draw, story, left, top, width):
    """Paint a single story and hand back the height it used."""
    draw.text((left, top), story["place"], font=TAG_FONT, fill=CRIMSON)
    cursor = top + 29
    for row in split_to_width(story["title"], TITLE2_FONT, width):
        draw.text((left, cursor), row, font=TITLE2_FONT, fill=TEXT)
        cursor += 33
    cursor += 5
    for row in split_to_width(story["deck"], DECK_FONT, width):
        draw.text((left, cursor), row, font=DECK_FONT, fill=MUTED)
        cursor += 25
    return cursor - top


def build_page():
    page = PIL.Image.new("RGB", SIZE, BACKGROUND)
    draw = PIL.ImageDraw.Draw(page)

    centered(draw, "WORLD NEWS", TITLE_FONT, 34, TEXT)
    draw.line([(48, 148), (976, 148)], fill=TEXT, width=3)
    centered(draw, DAY, DATE_FONT, 164, TEXT)
    draw.line([(48, 212), (976, 212)], fill=TEXT, width=5)
    # A crimson accent rule under the dateline, so the masthead reads
    # as one block before the stories begin.
    draw.line([(48, 220), (976, 220)], fill=CRIMSON, width=4)

    edge = 48
    space = 40
    col = (SIZE[0] - 2 * edge - space) // 2
    row_h = 230
    first = 252
    for pos, story in enumerate(STORIES):
        x = edge + (pos % 2) * (col + space)
        y = first + (pos // 2) * row_h
        story_block(draw, story, x, y, col)
        if pos % 2 == 0:
            mid = x + col + space // 2
            draw.line([(mid, y + 4), (mid, y + row_h - 36)],
                      fill=DIVIDER, width=2)

    draw.line([(48, 950), (976, 950)], fill=TEXT, width=2)
    centered(draw, "Six stories from around the world  •  28 November 2026",
             FOOT_FONT, 966, MUTED)
    return page


def main():
    out_path = os.path.join(HERE, "entry.png")
    build_page().save(out_path, "PNG", optimize=True)


if __name__ == "__main__":
    main()
