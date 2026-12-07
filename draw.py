#!/usr/bin/env python3
"""Draw the news-image-20261207 entry: 7 December 2026 world news in one image.

Renders three candidate layouts (A hero+grid, B equal 2x3 grid,
C single-column list) so they can be compared, plus the selected
layout to entry.png. Deterministic: fixed fonts, no randomness.
"""
from PIL import Image, ImageDraw, ImageFont
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"

def F(path, size):
    return ImageFont.truetype(path, size)

BG = (250, 248, 243)
INK = (18, 18, 20)
RED = (178, 24, 32)
NAVY = (16, 42, 84)
GREY = (90, 90, 96)

STORIES = [
    ("ISRAEL", RED,
     "Eisenkot: I have formed\na new government",
     "Ex-army chief tells President Herzog his\nemergency coalition is ready. Knesset\nconfidence vote within a week could end\nNetanyahu's tenure as prime minister."),
    ("STRAIT OF HORMUZ", NAVY,
     "Iran: two tankers hit\nmines, catch fire",
     "Tehran says two oil tankers struck naval\nmines on Sunday. UK monitors: a tanker off\nthe UAE was hit by a projectile; crew safe."),
    ("PAKISTAN", NAVY,
     "2,000-kg car bomb in\ndeadly mine attack",
     "Officials reveal huge bomb in the Reko Diq\ncopper-gold mine raid in Balochistan.\nHostages were taken; Barrick halts work."),
    ("GAZA", NAVY,
     "Israel says strike killed\nHamas military chief",
     "Israel announces it killed the chief of\nHamas's military wing in Gaza, in a strike\nreported on 7 December."),
    ("DR CONGO", NAVY,
     "Deadly fighting derails\nEbola response",
     "UN: renewed violence in DR Congo is\nderailing the response to Ebola, as fighting\ncuts access for health teams."),
    ("AUSTRALIA", NAVY,
     "Bondi Beach marks one\nyear since terror attack",
     "Thousands gather at Sydney's Bondi Beach\nto mark one year since the antisemitic\nterror attack, the country's deadliest\nmass shooting in decades."),
]

def header(d, W=1024):
    d.rectangle([0, 0, W, 118], fill=INK)
    d.text((36, 18), "THE WORLD IN ONE DAY", font=F(SERIF_B, 52), fill=(255, 255, 255))
    d.text((36, 80), "MONDAY  7 DECEMBER 2026  -  WORLD NEWS SUMMARY", font=F(SANS_B, 21), fill=(255, 205, 60))

def wrap_panel(d, x, y, w, h, story, big=False):
    tag, color, head, body = story
    d.rectangle([x, y, x + w, y + h], outline=(200, 198, 190), width=2)
    d.rectangle([x, y, x + w, y + 34], fill=color)
    d.text((x + 14, y + 7), tag, font=F(SANS_B, 19), fill=(255, 255, 255))
    d.multiline_text((x + 14, y + 48), head, font=F(SANS_B, 30 if big else 27), fill=INK, spacing=4)
    lines = head.count("\n") + 1
    d.multiline_text((x + 14, y + 52 + lines * (38 if big else 35)), body, font=F(SANS, 20), fill=(40, 40, 46), spacing=5)

def layout_a():
    img = Image.new("RGB", (1024, 1024), BG); d = ImageDraw.Draw(img); header(d)
    wrap_panel(d, 28, 138, 968, 268, STORIES[0], big=True)
    pos = [(28, 424), (508, 424), (28, 700), (508, 700)]
    # only 4 slots in v1 grid; stories 1..4
    for p, s in zip(pos, STORIES[1:5]):
        wrap_panel(d, p[0], p[1], 488, 258, s)
    img.save(os.path.join(HERE, "cand_a.png")); return img

def layout_b():
    img = Image.new("RGB", (1024, 1024), BG); d = ImageDraw.Draw(img); header(d)
    pos = [(28, 138), (508, 138), (28, 424), (508, 424), (28, 710), (508, 710)]
    for p, s in zip(pos, STORIES):
        wrap_panel(d, p[0], p[1], 488, 268, s)
    img.save(os.path.join(HERE, "cand_b.png")); return img

def layout_c():
    img = Image.new("RGB", (1024, 1024), BG); d = ImageDraw.Draw(img); header(d)
    y = 138
    for s in STORIES:
        tag, color, head, body = s
        d.rectangle([28, y, 996, y + 138], outline=(200, 198, 190), width=2)
        d.rectangle([28, y, 218, y + 138], fill=color)
        d.text((42, y + 56), tag, font=F(SANS_B, 17), fill=(255, 255, 255))
        d.text((238, y + 12), head.replace("\n", " "), font=F(SANS_B, 25), fill=INK)
        d.multiline_text((238, y + 56), body, font=F(SANS, 19), fill=(40, 40, 46), spacing=4)
        y += 146
    img.save(os.path.join(HERE, "cand_c.png")); return img

def layout_final():
    """Selected layout B, refined: all six stories in a 2x3 grid,
    tighter panels plus a source line in the foot space."""
    img = Image.new("RGB", (1024, 1024), BG); d = ImageDraw.Draw(img); header(d)
    pos = [(28, 138), (508, 138), (28, 418), (508, 418), (28, 698), (508, 698)]
    for p, s in zip(pos, STORIES):
        wrap_panel(d, p[0], p[1], 488, 262, s)
    d.text((28, 978), "Sources: Reuters - AP - AFP - UN News - 1News, reported 6-7 Dec 2026",
           font=F(SANS, 18), fill=GREY)
    img.save(os.path.join(HERE, "entry.png")); return img

if __name__ == "__main__":
    layout_a(); layout_b(); layout_c(); layout_final()
    print("candidates + entry written")
