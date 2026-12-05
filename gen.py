#!/usr/bin/env python3
"""Render the olive/ivory Friday 4 December 2026 world-news sheet."""
from PIL import Image, ImageDraw, ImageFont
import textwrap

W = H = 1024
OLIVE_D = (39, 50, 28)
OLIVE = (82, 99, 50)
OLIVE_M = (122, 138, 82)
OLIVE_P = (214, 220, 188)
IVORY = (250, 246, 231)
IVORY_D = (241, 234, 211)
INK = (31, 36, 25)
RUST = (176, 79, 36)
GOLD = (190, 145, 42)
WHITE = (255, 253, 246)

FD = "/usr/share/fonts/truetype/dejavu/"
def F(size, bold=True):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(FD + name, size)

img = Image.new("RGB", (W, H), OLIVE_D)
d = ImageDraw.Draw(img)

def rect(x0, y0, x1, y1, fill, outline=None, width=1):
    d.rectangle([x0, y0, x1, y1], fill=fill, outline=outline, width=width)

def wrap(text, font, width):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=font) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines

def text_block(x, y, text, font, fill, width, leading, max_lines=9):
    for line in wrap(text, font, width)[:max_lines]:
        d.text((x, y), line, font=font, fill=fill)
        y += leading
    return y

def chip(x, y, label, fill, fg=WHITE, font=None):
    font = font or F(11)
    w = d.textlength(label, font=font) + 14
    d.rounded_rectangle([x, y, x + w, y + 19], 9, fill=fill)
    d.text((x + 7, y + 3), label, font=font, fill=fg)
    return x + w

# ---- bottom ticker (pale ivory strip) ----
rect(52, 986, W, H, IVORY)
ticker = ("FRIDAY 4 DEC 2026  •  PAPUA TOLL 64  •  HORMUZ CLAIM UNVERIFIED  •  "
          "US JOBS -6,000  •  RBI 6.00%  •  BTC ~$51,100")
d.text((64, 996), ticker, font=F(14), fill=INK)

# ---- left vertical masthead (pale ivory, inverted) ----
rect(0, 0, 52, H, IVORY)
mast = Image.new("RGBA", (940, 52), (0, 0, 0, 0))
md = ImageDraw.Draw(mast)
md.text((8, 10), "WORLD NEWS — FRIDAY 4 DEC 2026 — 41 STORIES",
        font=F(24), fill=OLIVE_D)
mast = mast.rotate(90, expand=True)
img.paste(mast, (0, 44), mast)
d = ImageDraw.Draw(img)

# ---- hero left-top: story 5 Hormuz claim (pale) ----
rect(52, 0, 340, 200, (247, 232, 205))
chip(64, 10, "5  IRAN · HORMUZ", RUST, font=F(13))
chip(202, 10, "CLAIM", OLIVE_D, font=F(13))
d.text((64, 36), "3 TANKERS 'HIT", font=F(27), fill=INK)
d.text((64, 66), "MINES, BURNED'", font=F(27), fill=INK)
text_block(64, 100, "IRGC claimed Friday three tankers hit mines overnight: "
           "2 north of Khasab, 1 near Musandam. No names or casualties given; "
           "NOT independently verified.",
           F(12, False), INK, 264, 15, 5)
# tanker silhouette + waves
d.text((64, 176), "AP · Arab News", font=F(11), fill=(70, 66, 48))
d.polygon([(170, 178), (326, 178), (312, 192), (184, 192)], fill=OLIVE_D)
rect(246, 162, 280, 178, OLIVE_D)
rect(206, 169, 234, 178, RUST)
for wx in range(170, 326, 24):
    d.arc([wx, 188, wx + 20, 199], 180, 360, fill=OLIVE, width=3)

# ---- hero right of it: story 1 Papua (dark olive, inverted) ----
rect(340, 0, 700, 200, OLIVE_D)
# mountain scene band
d.polygon([(340, 200), (420, 162), (490, 200)], fill=OLIVE_M)
d.polygon([(450, 200), (545, 154), (635, 200)], fill=OLIVE)
d.polygon([(580, 200), (650, 168), (700, 200)], fill=OLIVE_P)
d.ellipse([640, 12, 682, 54], fill=GOLD)
chip(352, 10, "1  INDONESIA · PAPUA", RUST, font=F(13))
d.text((352, 36), "UNREST TOLL", font=F(34), fill=IVORY)
d.text((352, 72), "64 DEAD", font=F(44), fill=GOLD)
text_block(352, 120, "Police said Friday: 62 dead in Papua + 2 in Kendari; "
           "69 injured, 11,111 displaced; 39 dead in Wamena. Unrest mainly 1–2 Dec.",
           F(13, False), IVORY, 336, 16, 3)
chip(352, 172, "Reuters · AP — OFFICIAL", IVORY, fg=INK, font=F(11))

# ---- dark rust number strip, under heroes ----
rect(52, 200, 700, 244, RUST)
nums = [("64", "Papua toll"), ("-6,000", "US Nov jobs"), ("6.00%", "India repo"),
        ("~$51,100", "Bitcoin Fri"), ("8,700t", "N. Korea sub"), ("23 yrs", "Yoon sentence")]
for i, (big, small) in enumerate(nums):
    x = 62 + i * 108
    d.text((x, 205), big, font=F(17), fill=IVORY)
    d.text((x, 226), small, font=F(10, False), fill=(255, 226, 196))
    if i:
        d.line([(x - 8, 206), (x - 8, 238)], fill=GOLD, width=1)

# ---- main cards 2,3,4,6-13 + legend ----
cards = [
 ("2", "RUSSIA · SAROV", "5 workers died Thu night 3 Dec at the nuclear-weapons centre, disclosed Friday. Powder charge exploded at a conventional site; radiation normal. Reuters · AP"),
 ("3", "UKRAINE · WAR", "Kyiv said it struck Sverdlov plant, Dzerzhinsk, overnight into Friday, plus 53rd GRAU Arsenal; 2 sites damaged. Reuters · Ukr. Staff"),
 ("4", "GAZA · AID", "Winter Emergency Committee Friday called sites “disaster zones”, urged higher ground. 22,500 tents figure announced Thursday. Anadolu · ANTARA"),
 ("6", "RUSSIA–UK/FRANCE", "Transcript row grew Friday: UK envoy Nigel Casey told Russia's MFA the Burnham–Macron transcript is fake; France summoned a Russian official. Reuters · AP"),
 ("7", "UNITED STATES · JOBS", "November payrolls fell 6,000 vs Reuters poll +90,000; unemployment eased 4.1% to 4.0% as the labour force shrank. October revised to +144,000. Reuters · BLS — OFFICIAL"),
 ("8", "INDIA · RATES", "RBI raised repo rate 50bp Friday, 5.50% to 6.00%, MPC 5–1. Oct inflation 6.09%, above 6% cap; “calibrated tightening”. RBI · Reuters"),
 ("9", "MARKETS · CRYPTO", "Bitcoin tested $50,000 Friday, near $51,100 in a Friday snapshot, lowest since Aug 2024. US spot Bitcoin ETFs lost $715.6m on Thursday. CoinDesk · Reuters"),
 ("10", "TECH · OPENAI", "WSJ reported Friday annualised revenue to end-November about $50bn, flat for about two months and near 20% below the Q4 internal target; Nvidia fell about 4% early. WSJ · Investopedia"),
 ("11", "S. KOREA · COURTS", "Seoul appeals court Friday cut Yoon Suk Yeol's sentence 30 to 23 years over the drone to North Korea and 2024 martial-law pretext; Kim Yong-hyun 23 years, Yeo In-hyung 10. Reuters · Yonhap"),
 ("12", "N. KOREA · SUBMARINE", "S. Korean intel disclosed Friday: first nuclear-powered sub exterior, said 8,700t, nearing final construction; reactor/timing unclear. Reuters · Yonhap"),
 ("13", "SAUDI · HOUTHI", "Saudi air defence intercepted a Houthi cruise missile toward Riyadh Friday, 2nd straight night. Debris injuring 4 was Thursday. Al Jazeera · SPA"),
]
for idx, (num, title, body) in enumerate(cards):
    col, row = idx % 3, idx // 3
    x0, y0 = 52 + col * 216, 244 + row * 93
    x1, y1 = x0 + 216, y0 + 93
    dark = (col + row) % 2 == 0
    rect(x0, y0, x1, y1, OLIVE_D if dark else IVORY_D,
         outline=OLIVE_M, width=1)
    d.ellipse([x0 + 7, y0 + 6, x0 + 31, y0 + 30], fill=GOLD if dark else RUST)
    tw = d.textlength(num, font=F(13))
    d.text((x0 + 19 - tw / 2, y0 + 10), num, font=F(13), fill=INK if dark else WHITE)
    d.text((x0 + 36, y0 + 9), title, font=F(13), fill=GOLD if dark else OLIVE_D)
    text_block(x0 + 9, y0 + 31, body, F(11, False), IVORY if dark else INK, 202, 11, 5)
# legend card (12th cell, pale inverted)
x0, y0 = 484, 523
rect(x0, y0, 700, 616, IVORY)
d.text((x0 + 10, y0 + 8), "HOW TO READ", font=F(15), fill=RUST)
text_block(x0 + 10, y0 + 32, "13 main stories numbered 1–13. CLAIM = unverified. "
           "28 more Friday stories, 14–41, at right. Sources on every story.",
           F(11, False), INK, 200, 14, 4)

# ---- ALSO column 14-41, pale right column ----
also = [
 "OECD lifts world growth to 3.2% in 2026, 3.3% in 2027–28 — OECD · Reuters",
 "EU duties: China tyres 23.89–24.01%, thermal paper 28.8–70.5%, 5 yrs — Reuters · MLex",
 "Mercosur leaders meet in Montevideo amid Milei–Lula tension — Reuters · CNA",
 "Abby Choi ex-husband + 2 ex-in-laws guilty, Hong Kong life jail — AP · BBC",
 "Ethiopia: amended constitution effective 8 Dec; passed Thu 3 Dec — Abay Times · EBC",
 "France + UK lead Paris “shadow fleet” talks, ~40 states — Reuters · Le Monde",
 "Estonia FM: would close Baltic to Russia if it attacks EU/NATO — Spiegel · DW",
 "Kyiv mourning Fri; sometimes 700MW of 1,600MW needed — Reuters · SRN",
 "4 Syrian officers' bodies reach Damascus; died Thu in Saudi — SANA · Middle East Eye",
 "Trump: Putin not expected at Florida G20 14–15 Dec — AP · NY Post",
 "Bolton sentencing Fri 09:30 EST; 5 yrs + $2.25m sought — Reuters · AP",
 "Japan weighs ~¥70tn ($439bn) 5-yr defence budget, not final — Reuters · Traders Union",
 "France to back EU Tesla assisted-driving authorisation, vote 15 Dec — Reuters",
 "Six EU public banks plan ≥€500m defence funds, possible 2027 — Reuters · Euronext",
 "Tesla assisted-driving upgrade starts, some China models — Reuters",
 "Kioxia files draft US listing; buyback up to 25%, ¥2.2tn — Reuters · Morningstar",
 "AirAsia carbon surcharge RM2–RM15 intl from 15 Jan — Reuters · AFP",
 "Sensex +429.57 (0.52%) to 83,796.94; Nifty +50.40 — Hindu BusinessLine",
 "STOXX 600 -0.25% to 654.91 at 08:00 GMT, Europe opens lower — Reuters · Sharecast",
 "Brent ~$93, gold ~$3,735/oz Fri amid US–Iran tension — Moneycontrol · HBL",
 "Verstappen Abu Dhabi FP1 1:26.381, Leclerc +0.254 — BBC · F1i",
 "Real Madrid extend captain Valverde to 30 Jun 2031 — Real Madrid · Reuters",
 "Andhra 204/5 beat Punjab 203/8, first Syed Mushtaq Ali final — IANS",
 "KL Rahul replaces Shreyas Iyer as India ODI vice-captain — Reuters · ESPNcricinfo",
 "Capt Amarinder Singh quits BJP, returns to Congress — HBL · Devdiscourse",
 "Esther Wanja Muthoni home in Kenya; verdict overturned 28 Nov — People Daily",
 "M5.3 quake 12:47 UTC, 113km NW of Lata, Solomon Is., 10km deep — USGS",
 "Baroda 167/3 beat Vidarbha 162 by 7 wkts; Sunday final v Andhra — Hollywoodbets",
]
rect(700, 0, W, 986, OLIVE_D)
d.line([(700, 0), (700, 986)], fill=GOLD, width=3)
d.text((712, 8), "ALSO FRIDAY · 14–41", font=F(17), fill=GOLD)
for i, item in enumerate(also):
    y = 36 + i * 33
    if i % 2 == 0:
        rect(704, y - 2, 1020, y + 31, OLIVE)
    d.text((710, y + 4), str(14 + i), font=F(12), fill=GOLD)
    text_block(738, y, item, F(11, True), IVORY, 278, 14, 2)

# ---- DATE CHECK, pale ivory bottom-centre (inverted) ----
rect(452, 616, 700, 986, IVORY)
d.text((464, 626), "DATE CHECK", font=F(20), fill=RUST)
d.text((464, 650), "NOT FRIDAY NEWS", font=F(13), fill=OLIVE_D)
text_block(464, 674, "Quarantined Thu 3 Dec: Hormuz 1-tanker claim (3-tanker claim also "
           "1 Dec) · Gaza 22,500 tents announced · Houthi debris injured 4 in Riyadh · "
           "Sarov blast Thu night, disclosed Fri · Papua unrest mainly 1–2 Dec · "
           "Ethiopia amendments passed Thu.",
           F(11, False), INK, 224, 14, 9)
text_block(464, 830, "Also 3 Dec, not today: González back in Venezuela · Carney 2030 "
           "emissions miss · Kyiv mall strike, 4 dead · Nepal 3,915 declared dead · "
           "WMO El Niño warning · Kim Jong Un home from China · Huang Senate testimony.",
           F(11, False), (70, 66, 48), 224, 14, 9)

# ---- map, dark bottom-left quadrant, numbered pins ----
rect(52, 616, 452, 986, (24, 32, 18))
d.text((64, 626), "WHERE IT HAPPENED", font=F(17), fill=GOLD)
d.text((320, 630), "pins = numbers", font=F(11, False), fill=IVORY)
MX0, MY0, MW, MH = 62, 660, 380, 306
def proj(lon, lat):
    return (MX0 + (lon + 180) / 360 * MW, MY0 + (76 - lat) / 138 * MH)
continents = [
 [(-168,66),(-140,70),(-125,72),(-110,68),(-95,69),(-85,66),(-80,73),(-75,62),(-65,50),(-70,44),(-76,35),(-81,26),(-84,30),(-90,21),(-97,16),(-105,20),(-114,29),(-122,37),(-124,46),(-132,56),(-152,60),(-168,66)],
 [(-80,9),(-72,12),(-62,10),(-52,5),(-44,-3),(-35,-8),(-39,-15),(-48,-26),(-57,-38),(-65,-45),(-70,-54),(-74,-50),(-73,-37),(-70,-20),(-75,-15),(-80,-5),(-80,9)],
 [(-17,15),(-10,31),(0,36),(10,37),(20,32),(32,31),(35,28),(43,12),(51,12),(48,5),(40,-6),(40,-16),(35,-24),(28,-33),(19,-35),(14,-22),(12,-15),(9,-1),(9,4),(-8,5),(-17,15)],
 [(-9,43),(-2,49),(0,51),(8,54),(8,57),(18,56),(21,60),(25,66),(32,70),(45,68),(60,69),(80,73),(105,77),(130,72),(155,70),(178,66),(170,60),(158,52),(142,50),(140,40),(129,33),(122,31),(120,25),(108,12),(104,6),(100,8),(98,16),(92,16),(89,22),(80,13),(77,8),(72,20),(66,25),(57,27),(52,29),(48,30),(43,12),(39,21),(35,28),(36,36),(27,37),(23,36),(19,42),(12,44),(3,43),(-2,37),(-9,37),(-9,43)],
 [(113,-22),(114,-34),(124,-33),(136,-35),(146,-39),(150,-37),(153,-27),(146,-19),(142,-11),(136,-12),(132,-11),(126,-14),(122,-17),(113,-22)],
]
for poly in continents:
    d.polygon([proj(lon, lat) for lon, lat in poly], fill=OLIVE_P, outline=GOLD)
pins = [(1,138,-4,-14,-16),(2,43,55,-14,-14),(3,44,57,10,-16),(4,34,32,-16,2),
        (5,57,27,8,4),(6,3,49,-14,-12),(7,-77,39,0,0),(8,73,19,0,4),
        (9,-32,16,0,0),(10,-122,37,-6,-14),(11,127,37,8,8),(12,126,40,10,-14),
        (13,47,25,-16,10)]
for num, lon, lat, dx, dy in pins:
    x, y = proj(lon, lat)
    x, y = x + dx, y + dy
    d.ellipse([x-10, y-10, x+10, y+10], fill=RUST, outline=WHITE, width=2)
    tw = d.textlength(str(num), font=F(11))
    d.text((x - tw/2, y - 7), str(num), font=F(11), fill=WHITE)

img.save("entry.png", optimize=True)
print("entry.png written", img.size)
