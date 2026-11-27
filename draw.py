#!/usr/bin/env python3
"""Draw 'The World in One Day - 27 November 2026' as a 1024x1024 PNG.

A newspaper front page drawn with Pillow: masthead, one hero story
with a small bar chart, four panels and a ticker strip. Every story
is Friday 27 November 2026 news, verified as listed in NOTES.md.
"""

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (248, 244, 236)
INK = (24, 22, 18)
FAINT = (96, 90, 80)
ACCENT = (163, 22, 33)
RULE = (24, 22, 18)
CHART = (38, 84, 124)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if draw.textlength(trial, font=fnt) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, xy, text, fnt, width, fill=INK, leading=1.28):
    x, y = xy
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += int(fnt.size * leading)
    return y


def panel(draw, x, y, w_, kicker, headline, body):
    draw.text((x, y), kicker, font=font(SANS_B, 15), fill=ACCENT)
    y2 = text_block(draw, (x, y + 24), headline, font(SERIF_B, 26), w_,
                    leading=1.18)
    text_block(draw, (x, y2 + 6), body, font(SANS, 16), w_, leading=1.3)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 48  # margin
    right = W - M

    # ---- masthead ----
    d.line([(M, 34), (right, 34)], fill=RULE, width=3)
    title = "THE WORLD IN ONE DAY"
    tf = font(SERIF_B, 63)
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, 48), title, font=tf, fill=INK)
    d.line([(M, 132), (right, 132)], fill=RULE, width=1)
    d.text((M, 142), "FRIDAY 27 NOVEMBER 2026", font=font(SANS_B, 19),
           fill=INK)
    tag = "ONE DAY'S NEWS, IN ONE PICTURE"
    tagf = font(SANS, 15)
    d.text((right - d.textlength(tag, font=tagf), 144), tag, font=tagf,
           fill=FAINT)
    d.line([(M, 172), (right, 172)], fill=RULE, width=3)

    # ---- hero ----
    hy = 190
    d.text((M, hy), "GLOBAL MARKETS", font=font(SANS_B, 16), fill=ACCENT)
    hy = text_block(
        d, (M, hy + 26),
        "Shares steady after a bruising month — "
        "and the dollar reigns",
        font(SERIF_B, 45), right - M, leading=1.16)
    stand = ("Asian markets steadied on Friday as a holiday lull gave "
             "investors respite from an AI-jittered month, while the "
             "dollar — lifted by safe-haven demand and rate-hike bets — "
             "closed on a third straight monthly gain, its index at "
             "103.8. US futures pointed higher as Wall Street prepared "
             "to reopen after the Thanksgiving closure.")
    text_block(d, (M, hy + 12), stand, font(SANS, 18), 560, leading=1.32)

    # mini bar chart, right of the standfirst
    cx, cy = 656, hy + 10
    d.text((cx, cy), "FRIDAY IN ASIA", font=font(SANS_B, 14), fill=FAINT)
    rows = [("Nikkei 225", 0.7), ("South Korea", 2.0),
            ("Asia-Pacific ex-Japan", 0.5), ("S&P 500 futures", 0.8)]
    by = cy + 24
    for name, val in rows:
        d.text((cx, by), name, font=font(SANS, 14), fill=INK)
        bw = int(val / 2.0 * 120)
        d.rectangle([cx, by + 19, cx + bw, by + 29], fill=CHART)
        d.text((cx + bw + 8, by + 16), "+%.1f%%" % val,
               font=font(SANS_B, 14), fill=INK)
        by += 40

    d.line([(M, 528), (right, 528)], fill=RULE, width=1)

    # ---- panels, row 1 ----
    colw = 448
    x2 = M + colw + 32
    panel(d, M, 548, colw, "ENERGY",
          "Brent nears month's high as Hormuz attacks go on",
          "Brent crude hovered near this month's high at $96.19 a "
          "barrel, up 3.9% on the week — its first weekly rise in "
          "four — as attacks on tankers in the Strait of Hormuz and "
          "on Saudi energy sites kept supply fears alive. WTI crude "
          "rose to $85.41.")
    panel(d, x2, 548, colw, "POLITICS — NEW ZEALAND",
          "Coalition falls one seat short in final count",
          "Final election results on Friday gave Prime Minister "
          "Christopher Luxon's centre-right coalition 65 seats — one "
          "short of a majority in the 130-seat parliament. He must "
          "now court the centrist Opportunity Party and its seven "
          "seats. Labour took 36.")
    d.line([(M + colw + 16, 548), (M + colw + 16, 724)], fill=FAINT,
           width=1)
    d.line([(M, 736), (right, 736)], fill=RULE, width=1)

    # ---- panels, row 2 ----
    panel(d, M, 756, colw, "AUSTRALIA",
          "Canberra sanctions two over antisemitic attacks",
          "Australia on Friday placed counter-terrorism financing "
          "sanctions on two people it says carried out antisemitic "
          "attacks in the country on behalf of Iran's Islamic "
          "Revolutionary Guard Corps.")
    panel(d, x2, 756, colw, "INDONESIA",
          "Jakarta bourse sanctions five companies",
          "The Indonesia Stock Exchange said on Friday it has "
          "sanctioned five companies that failed to clarify or "
          "correct discrepancies in controlling-shareholder data in "
          "their monthly share-ownership reports.")
    d.line([(M + colw + 16, 756), (M + colw + 16, 916)], fill=FAINT,
           width=1)

    # ---- ticker ----
    d.rectangle([0, 940, W, H], fill=INK)
    tick = ("TOKYO CORE INFLATION HITS 16-MONTH HIGH, BOOSTING THE CASE "
            "FOR A BOJ RATE HIKE  •  PHILIPPINES POSTS A RECORD $6.95BN "
            "TRADE DEFICIT FOR OCTOBER  •  JAPAN EYES A $353BN FIVE-YEAR "
            "DEFENCE PLAN")
    text_block(d, (M, 956), tick, font(SANS_B, 16), right - M,
               fill=(248, 244, 236), leading=1.35)

    img.save("entry.png", optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    main()
