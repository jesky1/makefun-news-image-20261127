#!/usr/bin/env python3
"""Draw the 27 November 2026 world-news front page as one 1024x1024 PNG.

Pure standard library (struct, zlib). No network, no clock, no randomness,
no external files: two runs on the same machine write byte-identical PNGs.
Writes entry.png next to this file.
"""

import struct
import zlib

W = H = 1024

PAPER = (247, 243, 232)
INK = (18, 18, 18)
NAVY = (20, 38, 74)
NAVY_LT = (38, 62, 110)
GOLD = (212, 175, 55)
RED = (178, 34, 34)
WHITE = (255, 255, 255)
GREY = (90, 88, 80)
RULE = (18, 18, 18)

# 5x7 bitmap font. Each glyph is 7 rows of 5 cells ('#' = ink).
GLYPHS = {
    "A": ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    "B": ("11110", "10001", "10001", "11110", "10001", "10001", "11110"),
    "C": ("01110", "10001", "10000", "10000", "10000", "10001", "01110"),
    "D": ("11110", "10001", "10001", "10001", "10001", "10001", "11110"),
    "E": ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
    "F": ("11111", "10000", "10000", "11110", "10000", "10000", "10000"),
    "G": ("01110", "10001", "10000", "10111", "10001", "10001", "01111"),
    "H": ("10001", "10001", "10001", "11111", "10001", "10001", "10001"),
    "I": ("01110", "00100", "00100", "00100", "00100", "00100", "01110"),
    "J": ("00111", "00010", "00010", "00010", "00010", "10010", "01100"),
    "K": ("10001", "10010", "10100", "11000", "10100", "10010", "10001"),
    "L": ("10000", "10000", "10000", "10000", "10000", "10000", "11111"),
    "M": ("10001", "11011", "10101", "10101", "10001", "10001", "10001"),
    "N": ("10001", "11001", "10101", "10011", "10001", "10001", "10001"),
    "O": ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    "P": ("11110", "10001", "10001", "11110", "10000", "10000", "10000"),
    "Q": ("01110", "10001", "10001", "10001", "10101", "10010", "01101"),
    "R": ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
    "S": ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
    "T": ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    "U": ("10001", "10001", "10001", "10001", "10001", "10001", "01110"),
    "V": ("10001", "10001", "10001", "10001", "10001", "01010", "00100"),
    "W": ("10001", "10001", "10001", "10101", "10101", "11011", "10001"),
    "X": ("10001", "10001", "01010", "00100", "01010", "10001", "10001"),
    "Y": ("10001", "10001", "01010", "00100", "00100", "00100", "00100"),
    "Z": ("11111", "00001", "00010", "00100", "01000", "10000", "11111"),
    "0": ("01110", "10001", "10011", "10101", "11001", "10001", "01110"),
    "1": ("00100", "01100", "00100", "00100", "00100", "00100", "01110"),
    "2": ("01110", "10001", "00001", "00110", "01000", "10000", "11111"),
    "3": ("11110", "00001", "00001", "01110", "00001", "00001", "11110"),
    "4": ("00010", "00110", "01010", "10010", "11111", "00010", "00010"),
    "5": ("11111", "10000", "11110", "00001", "00001", "10001", "01110"),
    "6": ("01110", "10000", "10000", "11110", "10001", "10001", "01110"),
    "7": ("11111", "00001", "00010", "00100", "01000", "01000", "01000"),
    "8": ("01110", "10001", "10001", "01110", "10001", "10001", "01110"),
    "9": ("01110", "10001", "10001", "01111", "00001", "00001", "01110"),
    ".": ("00000", "00000", "00000", "00000", "00000", "01100", "01100"),
    ",": ("00000", "00000", "00000", "00000", "01100", "00100", "01000"),
    ":": ("00000", "01100", "01100", "00000", "01100", "01100", "00000"),
    ";": ("00000", "01100", "01100", "00000", "01100", "00100", "01000"),
    "!": ("00100", "00100", "00100", "00100", "00100", "00000", "00100"),
    "?": ("01110", "10001", "00001", "00110", "00100", "00000", "00100"),
    "'": ("00100", "00100", "01000", "00000", "00000", "00000", "00000"),
    "-": ("00000", "00000", "00000", "01110", "00000", "00000", "00000"),
    "/": ("00001", "00010", "00010", "00100", "01000", "01000", "10000"),
    "%": ("11001", "11010", "00010", "00100", "01000", "01011", "10011"),
    "(": ("00010", "00100", "01000", "01000", "01000", "00100", "00010"),
    ")": ("01000", "00100", "00010", "00010", "00010", "00100", "01000"),
    "&": ("01100", "10010", "10100", "01000", "10101", "10010", "01101"),
    "$": ("00100", "01111", "10100", "01110", "00101", "11110", "00100"),
    "+": ("00000", "00100", "00100", "01110", "00100", "00100", "00000"),
    "=": ("00000", "00000", "11111", "00000", "11111", "00000", "00000"),
    " ": ("00000", "00000", "00000", "00000", "00000", "00000", "00000"),
}


class Canvas:
    def __init__(self):
        self.px = bytearray(PAPER[0:1] * 0)  # placeholder, replaced below
        self.buf = bytearray(W * H * 3)
        for i in range(0, len(self.buf), 3):
            self.buf[i], self.buf[i + 1], self.buf[i + 2] = PAPER

    def set(self, x, y, color):
        if 0 <= x < W and 0 <= y < H:
            i = (y * W + x) * 3
            self.buf[i], self.buf[i + 1], self.buf[i + 2] = color

    def rect(self, x, y, w, h, color):
        for yy in range(y, y + h):
            base = (yy * W + x) * 3
            for xx in range(w):
                i = base + xx * 3
                self.buf[i], self.buf[i + 1], self.buf[i + 2] = color

    def hline(self, x, y, w, color, thick=1):
        self.rect(x, y, w, thick, color)

    def text(self, x, y, s, scale, color, align="left"):
        s = s.upper()
        cw = 6 * scale
        total = len(s) * cw - scale
        if align == "center":
            x -= total // 2
        elif align == "right":
            x -= total
        for ci, ch in enumerate(s):
            glyph = GLYPHS.get(ch, GLYPHS[" "])
            ox = x + ci * cw
            for row in range(7):
                bits = glyph[row]
                for col in range(5):
                    if bits[col] == "1":
                        self.rect(ox + col * scale, y + row * scale,
                                  scale, scale, color)

    def text_width(self, s, scale):
        return len(s) * 6 * scale - scale

    def wrap(self, s, scale, max_w):
        max_chars = max_w // (6 * scale)
        lines, cur = [], ""
        for word in s.upper().split(" "):
            cand = word if not cur else cur + " " + word
            if len(cand) <= max_chars:
                cur = cand
            else:
                if cur:
                    lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
        return lines


def png_bytes(c):
    def chunk(kind, data):
        out = struct.pack(">I", len(data)) + kind + data
        return out + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)

    ihdr = struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)
    raw = bytearray()
    for y in range(H):
        raw.append(0)
        raw += c.buf[y * W * 3:(y + 1) * W * 3]
    idat = zlib.compress(bytes(raw), 9)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", idat) + chunk(b"IEND", b""))


TILES = [
    ("KUWAIT", RED, "IRAN DRONE STRIKE KILLS 2 ITALIANS",
     "Tehran denies role in the Kuwait attack on Rheinmetall technicians."),
    ("GAZA", RED, "ISRAELI STRIKES KILL 10 IN GAZA",
     "Hamas weighs response as the ceasefire strains."),
    ("CAIRO", RED, "TANKER FIRE KILLS 31 IN CAIRO",
     "Fuel truck overturns on the Ring Road; driver detained."),
    ("BANGKOK", RED, "REFINERY BLAST ROCKS BANGKOK",
     "Nine hurt, three critical, as Bangchak shuts all units."),
    ("UKRAINE", NAVY_LT, "RUSSIA HITS GRAIN SHIPS OFF ODESA",
     "Two cargo ships struck; N. Korea halts missile shipments to Moscow."),
    ("USA", NAVY_LT, "STORM HALTS MACY'S PARADE",
     "First postponement in 100 years; 500,000 lose power."),
]


def draw():
    c = Canvas()

    # ---- Masthead ----
    c.text(512, 26, "THE WORLD", 9, INK, align="center")
    c.text(512, 106, "FRIDAY, 27 NOVEMBER 2026", 3, INK, align="center")
    c.hline(32, 140, 960, RULE, 4)
    c.hline(32, 148, 960, RULE, 1)

    # ---- Hero: tariff blitz ----
    c.rect(32, 168, 960, 302, NAVY)
    c.text(52, 188, "LEAD - TRADE WAR", 2, GOLD)
    c.text(52, 216, "TRUMP'S TARIFF BLITZ", 4, WHITE)
    c.text(52, 248, "HITS 14 NATIONS", 4, WHITE)
    deck = [
        "Washington proposes 20% duties on China, rising to 40% if",
        "the trade truce lapses. India faces 17% with a deal, 25%",
        "without; the EU, Japan and Korea 15%.",
    ]
    for i, line in enumerate(deck):
        c.text(52, 300 + i * 18, line, 2, (220, 224, 232))
    # Bar chart: proposed tariff caps
    c.text(668, 188, "PROPOSED TARIFF CAPS", 2, GOLD)
    bars = [("CHINA", 20), ("INDIA", 25), ("VIETNAM", 35), ("EU", 15)]
    base_y = 440
    for i, (name, val) in enumerate(bars):
        bx = 668 + i * 78
        bh = val * 90 // 35
        c.rect(bx, base_y - bh, 56, bh, GOLD)
        c.text(bx + 28, base_y - bh - 18, str(val) + "%", 2, WHITE,
               align="center")
        c.text(bx + 28, base_y + 8, name, 2, WHITE, align="center")
    c.hline(660, 440, 300, (120, 130, 155), 2)
    c.text(52, 436, "SECTION 301 - EXCESS CAPACITY", 2, (160, 168, 182))

    # ---- Six news tiles ----
    col_w, row_h, gap = 312, 185, 12
    for idx, (kicker, color, head, brief) in enumerate(TILES):
        col, row = idx % 3, idx // 3
        x = 32 + col * (col_w + gap)
        y = 490 + row * (row_h + 10)
        c.rect(x, y, col_w, row_h, WHITE)
        c.rect(x, y, col_w, 6, color)
        c.rect(x + 14, y + 20, 10, 10, color)
        c.text(x + 32, y + 20, kicker, 2, color)
        lines = c.wrap(head, 3, col_w - 28)
        for i, line in enumerate(lines[:3]):
            c.text(x + 14, y + 46 + i * 22, line, 3, INK)
        blines = c.wrap(brief, 2, col_w - 28)
        by = y + 46 + len(lines[:3]) * 22 + 8
        for i, line in enumerate(blines[:3]):
            c.text(x + 14, by + i * 15, line, 2, GREY)

    # ---- Also today strip ----
    c.rect(32, 890, 960, 62, INK)
    strip = ("ALSO TODAY: IRAQ CLOSES TWO KURDISH BORDER CROSSINGS - "
             "NZ FINAL ELECTION RESULTS DUE - EU DEBATES EUR 1.6T BUDGET "
             "- BRENT CRUDE $94.81")
    slines = c.wrap(strip, 2, 960 - 28)
    for i, line in enumerate(slines[:2]):
        c.text(46, 902 + i * 18, line, 2, WHITE)

    # ---- Footer ----
    c.text(512, 972, "THE WORLD IN ONE DAY - 27 NOVEMBER 2026",
           2, INK, align="center")

    return png_bytes(c)


if __name__ == "__main__":
    data = draw()
    with open("entry.png", "wb") as f:
        f.write(data)
    print("wrote entry.png", len(data), "bytes")
