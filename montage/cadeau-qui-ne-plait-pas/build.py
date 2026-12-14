"""Short « Un cadeau qui ne te plaît pas, que faire sans gaspiller ? (1 Thessaloniciens 5.18) » — style 02, 9:16.
Lot 10 de 4 Shorts (actualité).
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

THEME = {"brand": "Foi et Finances", "title": "Foi et Finances - Un cadeau qui ne te plaît pas", "lang": "fr"}
COLS, ROWS = 3, 15
s.setup(here=HERE, duration=68.03, cols=COLS, rows=ROWS, theme=THEME)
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
    print('  ! absent', prefix, after)
    return round(after + 0.6, 2)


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

SC = S[:15]



L = [0.0, 10.0, 14.7, 21.0, 23.1, 27.0, 29.8, 34.5, 38.8, 44.9, 50.5, 55.7, 60.8, 65.4, 65.4, 65.4]

cam(L[0], SC[0])
sticker(SC[0], 'baton-cadeau-decu', 20, 650, 560, 0.0, rot=-2, instant=True)
headline(SC[0], 280, ['Il ne te', '[plaît] pas'], L[0]+0.1, kicker='Le cadeau est ouvert', hl_t=W("plaît", L[0], 0), size=112)
bigword('Cinq réflexes', L[1]-1.2, 1.0, y=1260, size=88)
hit(L[1]-1.2+0.4, 0.9)

cam(L[1], SC[1])
headline(SC[1], 280, ['Pas de', "l'[ingratitude]"], L[1]+0.1, kicker='Se poser la question', hl_t=W("ingratitude", L[1], 0), size=100)
sticker(SC[1], 'baton-pense', 60, 650, 360, L[1]+0.3, rot=-2)
tag(SC[1], 70, 1130, "C'est de la gestion", W("gestion", L[1], 0), 'acc', 38)

cam(L[2], SC[2])
headline(SC[2], 280, ['[Rendre]', 'grâces'], L[2]+0.1, kicker='Première lettre aux Thessaloniciens', hl_t=W("Thessaloniciens", L[2], 0), size=116)
verse = "«&nbsp;" + m(0, "Rendez grâces") + " en toutes choses.&nbsp;»"
verse_block(SC[2], '1 Thessaloniciens 5.18', W('Thessaloniciens', L[2]), verse, L[3], [W("grâces", L[3], 0)], size=64, ref_label='1 THESSALONICIENS 5.18')
sticker(SC[2], "livre-croix-ouvert", 60, 1090, 320, L[2]+0.7, rot=-3)
sticker(SC[2], "croix-verte", 600, 1100, 190, L[3]+3.0, rot=4)

cam(L[4], SC[3])
headline(SC[3], 280, ['Merci de tout', '[cœur]'], L[4]+0.1, kicker='On peut', hl_t=W("cœur", L[4], 0), size=108)
sticker(SC[3], 'baton-merci-sincere', 60, 650, 420, L[4]+0.3, rot=-2)

cam(L[5], SC[4])
headline(SC[4], 280, ['Cinq', '[réflexes]'], L[5]+0.1, kicker='Voici', hl_t=W("réflexes", L[5], 0), size=108)
counter(SC[4], 70, 640, 0, 5, L[5]+0.3, 1.0, ' réflexes', 140)
sticker(SC[4], 'liste-cinq-etapes', 480, 880, 480, L[5]+0.3, rot=-2)

cam(L[6], SC[5])
headline(SC[5], 280, ['Remercie', '[sincèrement]'], L[6]+0.1, kicker='Réflexe 1', hl_t=W("sincèrement", L[6], 0), size=92)
sticker(SC[5], 'baton-merci-sincere', 60, 650, 420, L[6]+0.3, rot=-2)
tag(SC[5], 70, 1130, "Pour l'attention", W("attention", L[6], 0), 'acc', 40)

cam(L[7], SC[6])
headline(SC[6], 280, ['[Garde]', "l'utile"], L[7]+0.1, kicker='Réflexe 2', hl_t=W("garde", L[7], 0), size=120)
sticker(SC[6], 'baton-garde-utile', 60, 650, 460, L[7]+0.3, rot=-2)
tag(SC[6], 70, 1130, 'Pas par culpabilité', W("culpabilité", L[7], 0), 'acc', 40)

cam(L[8], SC[7])
headline(SC[7], 280, ['[Échanger], donner', 'ou revendre'], L[8]+0.1, kicker='Réflexe 3', hl_t=W("échanger", L[8], 0), size=92)
sticker(SC[7], 'baton-donne-revend', 60, 650, 520, L[8]+0.3, rot=-2)
tag(SC[7], 70, 1130, "Ce n'est pas mal", W("mal", L[8], 0), 'acc', 40)

cam(L[9], SC[8])
headline(SC[8], 280, ['Reste [discret]'], L[9]+0.1, kicker='Réflexe 4', hl_t=W("discret", L[9], 0), size=116)
sticker(SC[8], 'baton-discret-silence', 60, 650, 420, L[9]+0.3, rot=-2)
tag(SC[8], 70, 1130, 'Pas de publicité', W("publicité", L[9], 0), '', 38)
tag(SC[8], 70, 1210, 'Pas de blessure', W("blessure", L[9], 0), 'acc', 40)

cam(L[10], SC[9])
headline(SC[9], 280, ['Où va', "[l'argent] ?"], L[10]+0.1, kicker='Réflexe 5', hl_t=W("revente", L[10], 0), size=108)
sticker(SC[9], 'jarre-revente-destination', 60, 650, 460, L[10]+0.3, rot=-2)
tag(SC[9], 70, 1130, 'Dette ou réserve', W("réserve", L[10], 0), '', 40)
tag(SC[9], 70, 1210, 'Ou un don', W("don", L[10], 0), 'acc', 40)

cam(L[11], SC[10])
headline(SC[10], 280, ['Ce qui', '[circule] aide'], L[11]+0.1, kicker='Au final', hl_t=W("circule", L[11], 0), size=104)
sticker(SC[10], 'baton-donne-revend', 60, 650, 500, L[11]+0.3, rot=-2)
tag(SC[10], 70, 1130, 'Dans un placard, il ne sert à personne', W("personne", L[11], 0), 'acc', 30)

cam(L[12], SC[11])
headline(SC[11], 300, ["Qu'as-tu [fait]", 'du cadeau ?'], L[12]+0.1, kicker='À ton tour', hl_t=W("fait", L[12], 0), size=104)
cta = put(SC[11], 70, 760, CTA, "cta")
blur_in(cta, W("commentaire", L[12]) - 0.4, 14)
sfx("click", W("commentaire", L[12]) - 0.4, 0.8)
tag(SC[11], 70, 900, "Abonne-toi", W("abonne", L[12]), "acc", 48)
sticker(SC[11], "baton-pense", 700, 880, 210, L[12]+0.4, rot=3)

cam(L[15], SC[0])
bigword('Reconnaissant et sage', W("gestion", L[15]), 1.0, y=1260, size=120)
hit(W("gestion", L[15]), 0.9)

build(
    chapters=[('01', 'Cadeau', 0, 14.7), ('02', 'Verset', 14.7, 27.0), ('03', 'Réflexes', 27.0, 55.7), ('04', 'Action', 55.7, 68.03)],
    suppress=[(L[3], L[4]-0.1), (W("gestion", L[15]), DUR)],
)
