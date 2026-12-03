"""Short « Le piège du « je le mérite bien » » (Proverbes 25.28) — style 02, 9:16, ~76 s.
Lot 5 de 4 Shorts (banque).
Lancer : python3 build.py   (puis hyperframes check et hyperframes render -q draft)
"""
import difflib
import json
import os
import re
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "kit-style-02", "moteur"))
import style02 as s  # noqa: E402

THEME = {"brand": "Foi et Finances", "title": "Foi et Finances - Le piège du « je le mérite bien »", "lang": "fr"}
COLS, ROWS = 3, 15
s.setup(here=HERE, duration=76.1, cols=COLS, rows=ROWS, theme=THEME)
from style02 import *  # noqa: E402,F401,F403

ST = [(c if r % 2 == 0 else COLS - 1 - c, r) for r in range(ROWS) for c in range(COLS)]
S = ST
_TR = json.load(open(os.path.join(HERE, "transcript.json"), encoding="utf-8"))


def _norm(x):
    return re.sub(r"[^\w]+", "", unicodedata.normalize("NFC", x.lower()))


def W(prefix, after=0.0, nth=0):
    """Début (en secondes) du n-ième mot contenant `prefix`, après l'instant `after` (repli approximatif signalé)."""
    pn = _norm(prefix).rstrip("s")
    k = 0
    for w in _TR:
        if w["start"] >= after - 0.25 and pn in _norm(w["text"]):
            if k == nth:
                return round(w["start"], 2)
            k += 1
    cand = [w for w in _TR if after <= w["start"] <= after + 12]
    best = difflib.get_close_matches(_norm(prefix), [_norm(w["text"]) for w in cand], n=1, cutoff=0.55)
    for w in cand:
        if best and _norm(w["text"]) == best[0]:
            print("  ~ repli", prefix, "->", w["text"], w["start"])
            return round(w["start"], 2)
    raise KeyError((prefix, after))


def m(k, word):
    return f'<em class="hl m{k}"><span>{word}</span><i></i></em>'


CTA = '<svg viewBox="0 0 120 100"><path d="M10 12 h100 a8 8 0 0 1 8 8 v46 a8 8 0 0 1 -8 8 h-58 l-22 20 v-20 h-20 a8 8 0 0 1 -8 -8 v-46 a8 8 0 0 1 8 -8 z"/></svg>Réponds en commentaire'


def verse_block(stn, ref_txt, t_ref, verse_html, t_text, marks, size=54, ref_y=1420, ref_label=None):
    verse_html = verse_html.replace(" »", "&nbsp;»").replace("« ", "«&nbsp;").replace(" ;", "&nbsp;;").replace(" :", "&nbsp;:")
    tag(stn, 70, 600, ref_txt, t_ref, "acc", 52)
    sfx("spark", t_ref, 1.6)
    v = put(stn, 70, 710, f'<div class="h" style="font-size:{size}px;font-weight:700;line-height:1.22">{verse_html}</div>', "headline", f"width:{W_PX}px")
    blur_in(v, t_text - 0.1, 20)
    for k, mt in enumerate(marks):
        tween(f"#{v} .m{k} i", "scaleX: 0", 'scaleX: 1, duration: 0.45, ease: "power3.out"', mt)
    ref(stn, 70, ref_y, (ref_label or ref_txt.upper()) + " · LSG 1910", t_text + 0.3)


W_PX = 1080 - 2 * 70 - 60

S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15 = S[:15]


# --- S1 · accroche (aussi l'image de fin : la vidéo boucle)
cam(0, S1)
sticker(S1, "baton-panier-stress", 20, 650, 640, 0.0, rot=-2, instant=True)
headline(S1, 300, ["« Je le", "[mérite] bien »"], 0.0, kicker="La phrase qui coûte cher", hl_t=W("mérite", 0.0), size=104)
bigword("Trois mots", 4.7, 1.0, y=1260, size=120)
hit(5.0, 0.9)

# --- S2 · récompense
cam(9.2, S2)
headline(S2, 280, ["Un achat =", "une [récompense] ?"], 9.3, kicker="Après une journée difficile", hl_t=W("récompense", 9.2), size=88)
sticker(S2, "baton-soucieux", 60, 650, 320, 9.5, rot=-2)
tag(S2, 70, 1100, "Sur le moment, ça fait du bien", W("moment", 9.2), "acc", 34)

# --- S3 · l'excuse
cam(14.8, S3)
headline(S3, 280, ["Une [excuse]", "pour dépenser"], 14.9, kicker="Quand ça dérape", hl_t=W("excuse", 14.8), size=108)
sticker(S3, "baton-tente-carte", 60, 650, 440, 15.1, rot=-2)
tag(S3, 70, 1100, "Fatigué", W("fatigué", 14.8), "", 42)
tag(S3, 70, 1180, "Triste, stressé", W("stressé", 14.8), "", 42)
tag(S3, 70, 1260, "En colère", W("colère", 14.8), "acc", 42)

# --- S4 · le verset (Proverbes 25.28)
cam(22.3, S4)
headline(S4, 280, ["La [maîtrise]", "de soi"], 22.4, kicker="Livre des Proverbes", hl_t=W("maîtrise", 22.3), size=112)
verse = "«&nbsp;Celui qui n'est pas maître de lui&#8209;même est comme " + m(0, "une ville forcée et sans murailles") + ".&nbsp;»"
verse_block(S4, "Proverbes 25.28", W("Proverbes", 22.3), verse, 27.5, [W("ville", 27.4)], size=56, ref_label="PROVERBES 25.28")
sticker(S4, "livre-croix-ouvert", 60, 1090, 320, 22.9, rot=-3)
sticker(S4, "croix-verte", 600, 1100, 190, 31.0, rot=4)

# --- S5 · ville sans murailles
cam(32.0, S5)
headline(S5, 280, ["Une ville sans", "[murailles]"], 32.1, kicker="Sans défense", hl_t=W("murailles", 32.0), size=104)
sticker(S5, "ville-sans-murailles", 40, 650, 620, 32.3, rot=-2)
tag(S5, 70, 1250, "Chaque émotion passe", W("émotion", 32.0), "", 40)
tag(S5, 70, 1330, "Et emporte ton budget", W("budget", 34.0), "acc", 40)

# --- S6 · deux récompenses
cam(38.5, S6)
headline(S6, 280, ["Deux types de", "[récompenses]"], 38.6, kicker="Se récompenser", hl_t=W("récompenses", 38.5), size=88)
counter(S6, 70, 640, 0, 2, 38.8, 0.8, " types", 140)
sticker(S6, "balance-juste-coche", 480, 880, 480, 39.0, rot=3)

# --- S7 · récompense choisie
cam(42.7, S7)
headline(S7, 280, ["La récompense", "[choisie]"], 42.8, kicker="Celle qui fait du bien", hl_t=W("choisie", 42.7), size=96)
sticker(S7, "cadeau-prevu-calendrier", 40, 650, 620, 43.0, rot=-2)
tag(S7, 70, 1180, "Prévue", W("prévue", 42.7), "", 42)
tag(S7, 70, 1250, "Budgétée", W("budgétée", 42.7), "", 42)
tag(S7, 70, 1320, "Savourée", W("savourée", 42.7), "acc", 42)

# --- S8 · récompense émotionnelle
cam(46.3, S8)
headline(S8, 280, ["La récompense", "[émotionnelle]"], 46.4, kicker="Celle qui coûte", hl_t=W("émotionnelle", 46.3), size=84)
sticker(S8, "baton-presse", 60, 650, 440, 46.6, rot=-2)
tag(S8, 70, 1100, "Improvisée", W("improvisée", 46.3), "", 42)
tag(S8, 70, 1180, "Souvent regrettée", W("regrettée", 46.3), "acc", 42)

# --- S9 · la question
cam(52.3, S9)
headline(S9, 280, ["« Est-ce", "[prévu] ? »"], 52.4, kicker="Trois mots", hl_t=W("prévu", 53.0), size=130)
sticker(S9, "baton-test-trois-mots", 60, 650, 360, 52.6, rot=-2)

# --- S10 · deux tests
cam(55.0, S10)
headline(S10, 280, ["Deux [tests]", "rapides"], 55.1, kicker="Ensuite", hl_t=W("tests", 55.0), size=116)
sticker(S10, "baton-attend-banc", 40, 650, 620, 55.3, rot=-2)
tag(S10, 70, 1260, "Même en pleine forme ?", W("forme", 55.0), "", 38)
tag(S10, 70, 1340, "Plus près de mes objectifs ?", W("objectifs", 55.0), "acc", 36)

# --- S11 · enveloppe plaisir
cam(63.6, S11)
headline(S11, 280, ["Une enveloppe", "[plaisir]"], 63.7, kicker="Dans ton budget", hl_t=W("plaisir", 63.6), size=104)
sticker(S11, "baton-promenade-gratuite", 40, 650, 560, 63.9, rot=-2)
tag(S11, 70, 1250, "Une petite somme", W("petite", 63.6), "", 40)
tag(S11, 70, 1330, "Sans culpabilité", W("culpabilité", 63.6), "acc", 40)

# --- S12 · question aux spectateurs
cam(69.5, S12)
headline(S12, 300, ["Ta récompense", "[préférée] ?"], 69.6, kicker="À ton tour", hl_t=W("préférée", 69.5), size=100)
sticker(S12, "baton-pense", 700, 880, 210, 69.9, rot=3)
cta = put(S12, 70, 760, CTA, "cta")
blur_in(cta, W("commentaire", 69.5) - 0.4, 14)
sfx("click", W("commentaire", 69.5) - 0.4, 0.8)
tag(S12, 70, 900, "Abonne-toi", W("abonne", 69.5), "acc", 48)

# --- fin en boucle
cam(73.0, S1)
bigword("Sans l'émotion", W("émotion", 73.0), 1.0, y=1260, size=100)
hit(W("émotion", 73.0), 0.9)

# ================================================================ assemble
build(
    chapters=[("01", "Piège", 0, 22.3), ("02", "Verset", 22.3, 38.5), ("03", "Récompenses", 38.5, 69.5), ("04", "Action", 69.5, DUR)],
    suppress=[(27.5, 31.9)],
)
