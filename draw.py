#!/usr/bin/env python3
"""Local-only tooling: draws entry.png for 'Friday's World' (news-image-20261127).
NOT used by main.ts. Run: python3 draw.py  -> writes entry.png beside this file.
All 34 stories are real events reported Friday 27 November 2026.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (253, 253, 248)
INK = (17, 17, 17)
GREY = (90, 90, 86)
RED = (176, 30, 36)
BLUE = (28, 78, 128)
RULE = (200, 200, 192)
LIGHT = (243, 240, 230)

FD = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = FD + "DejaVuSerif-Bold.ttf"
SERIF = FD + "DejaVuSerif.ttf"
SANS_B = FD + "DejaVuSans-Bold.ttf"
SANS = FD + "DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_story(d, x, y, w, head, deck, hfont, dfont, max_head_lines=2):
    hl = wrap(d, head, hfont, w)[:max_head_lines]
    yy = y
    for ln in hl:
        d.text((x, yy), ln, font=hfont, fill=INK)
        yy += 17
    dl = wrap(d, deck, dfont, w)
    for ln in dl[:2]:
        d.text((x, yy), ln, font=dfont, fill=GREY)
        yy += 14
    return yy + 7


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # top red rule
    d.rectangle([0, 0, W, 8], fill=RED)

    # masthead
    title_f = font(SERIF_B, 62)
    d.text((W // 2, 14), "FRIDAY'S WORLD", font=title_f, fill=INK, anchor="ma")
    date_f = font(SANS_B, 17)
    d.text((W // 2, 88), "FRIDAY, 27 NOVEMBER 2026  •  ONE DAY, THE WHOLE WORLD",
           font=date_f, fill=RED, anchor="ma")
    d.line([24, 116, W - 24, 116], fill=INK, width=2)
    d.line([24, 120, W - 24, 120], fill=INK, width=1)

    # lead story
    d.rectangle([24, 130, W - 24, 196], fill=LIGHT)
    d.text((36, 136), "LEAD  •  EUROPE", font=font(SANS_B, 13), fill=RED)
    d.text((36, 154), "EU leaders fail to agree €45bn Ukraine loan",
           font=font(SERIF_B, 25), fill=INK)
    d.text((36, 182), "24 of 27 states back the loan; talks resume 17–18 December.",
           font=font(SANS, 13), fill=GREY)

    # columns
    hf = font(SANS_B, 13)
    df = font(SANS, 11)
    sec_f = font(SANS_B, 14)
    cols = [
        ("EUROPE", 24, [
            ("155 drones hit Ukraine overnight",
             "Russia launches 155 drones; 110 downed, one killed in Zaporizhzhia."),
            ("Russian sabotage in Europe up 16%",
             "IISS study finds a sharp rise in incidents in the year to September."),
            ("Spain ends election campaign",
             "Sánchez and Feijóo make final appeals; voters go to the polls Sunday."),
            ("Zelenskyy warns of new grid strikes",
             "President says Russia may hit Ukraine's power network again."),
            ("UK net migration falls to 77,000",
             "Lowest in nearly three decades, new figures show."),
            ("Depardieu ordered to stand trial",
             "French actor faces rape and sexual assault allegations in court."),
            ("London hit by 24-hour Tube strike",
             "Services halted as transport workers walk out for a day."),
            ("UK puts 100,000 reservists on alert",
             "First such call since the Cold War amid Russian threats."),
            ("German pay deal agreed",
             "Industrial employers and unions settle amid factory gloom."),
            ("Estonia scrambles NATO jets",
             "Air-threat warning issued over possible drone activity."),
            ("IAEA seeks Zaporizhzhia power fix",
             "Agency works to restore electricity to the nuclear plant."),
        ]),
        ("AMERICAS & MIDDLE EAST", 354, [
            ("Thanksgiving storms cut US power",
             "Severe weather leaves about a million customers without electricity."),
            ("Black Friday opens amid protests",
             "Amazon workers demonstrate in more than 20 countries."),
            ("Hackers breach US Air Force cloud",
             "Intruders hit the Cloud One platform, Reuters reports."),
            ("Trump questions US growth figures",
             "Calls for a probe after the estimate is revised up to 4.3%."),
            ("Canada court to rule on Quebec law",
             "Supreme Court takes up the religious-symbols ban for officials."),
            ("Mexico protests US cartel hotline",
             "Diplomatic row over a tip line for information on cartels."),
            ("Houthi missile hits Saudi refinery",
             "Aramco's Jazan plant struck; one Nepali worker killed."),
            ("Two tankers 'hit by mines' off Oman",
             "Iran reports the incidents; Brent crude nears $98 a barrel."),
            ("Israeli strikes kill 10 in Gaza",
             "Senior Hamas official among the dead, hospital officials say."),
            ("Erdogan signs Mecca defence pact",
             "Türkiye joins Saudi Arabia and Pakistan in the agreement."),
            ("Trump rejects Iran strike push",
             "Rebuffs Netanyahu over alleged chemical weapons claims."),
        ]),
        ("ASIA-PACIFIC • ECONOMY • SPORT", 684, [
            ("New Zealand coalition one seat short",
             "Official results: 65 of 130 seats; Opportunity Party holds the balance."),
            ("Seoul sends six fishermen home",
             "North Koreans rescued from a drifting boat are repatriated."),
            ("India frees 164 in fraud raid",
             "Foreign nationals rescued in a cyberfraud and trafficking bust."),
            ("Indonesia mine flood toll hits 13",
             "Thirteen more remain missing after the illegal gold mine floods."),
            ("Duterte rejects calls to resign",
             "Philippine vice-president defiant as impeachment proceeds."),
            ("Thailand, Myanmar agree river checks",
             "Twelve monitoring sites set up over suspected mining pollution."),
            ("UN warns of 16 hunger hotspots",
             "Up from 13 in June; Sudan, Yemen and Somalia worst hit."),
            ("Congo Ebola cases pass 12,000",
             "Outbreak reaches 12,021 cases and 5,904 deaths."),
            ("CPTPP opens talks with three more",
             "UAE, Indonesia and the Philippines seek to join the trade pact."),
            ("FIFA says hackers stole its data",
             "Personal and business information taken in a criminal cyberattack."),
            ("Gukesh, Sindarov draw again",
             "World title match level at 1.5–1.5 after a 60-move third game."),
        ]),
    ]
    # extra sport story appended under col 3 via footer of columns? Add as 12th in col 3
    cols[2][2].append(("Márquez to retire from MotoGP",
                       "Announces farewell after a record-equalling eighth title."))

    for sec, x, stories in cols:
        d.text((x, 208), sec, font=sec_f, fill=BLUE)
        d.line([x, 228, x + 316, 228], fill=RED, width=2)
        y = 236
        for head, deck in stories:
            y = draw_story(d, x, y, 316, head, deck, hf, df)
        # note: columns end at different heights; fine, timeline below at fixed y

    # timeline strip
    d.line([24, 878, W - 24, 878], fill=INK, width=1)
    d.text((24, 886), "THE DAY IN FIVE MOMENTS", font=font(SANS_B, 13), fill=RED)
    tl = [
        ("OVERNIGHT", "Russia fires 155 drones at Ukraine"),
        ("MORNING", "New Zealand election results confirmed"),
        ("AFTERNOON", "EU summit ends with no budget deal"),
        ("EVENING", "Houthi missile hits Jazan refinery"),
        ("NIGHT", "Brent crude nears $98 a barrel"),
    ]
    tw = (W - 48) / 5
    for i, (t, s) in enumerate(tl):
        x = 24 + i * tw
        d.text((x, 906), t, font=font(SANS_B, 11), fill=BLUE)
        for j, ln in enumerate(wrap(d, s, font(SANS, 11), tw - 14)):
            d.text((x, 922 + j * 13), ln, font=font(SANS, 11), fill=INK)

    # footer
    d.line([24, 968, W - 24, 968], fill=RULE, width=1)
    foot = ("Sources: Associated Press, Reuters, AFP via Open Chronicle; MyKhel; ICNX; "
            "Bang Sport Daily. All stories reported Friday 27 November 2026.")
    for j, ln in enumerate(wrap(d, foot, font(SANS, 10), W - 48)):
        d.text((24, 976 + j * 13), ln, font=font(SANS, 10), fill=GREY)
    d.text((W // 2, 1002), "FRIDAY'S WORLD  •  34 STORIES  •  FRIDAY, 27 NOVEMBER 2026",
           font=font(SANS_B, 11), fill=INK, anchor="ma")

    img.save("entry.png", optimize=True)
    print("saved entry.png")


if __name__ == "__main__":
    main()
