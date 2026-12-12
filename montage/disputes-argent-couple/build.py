"""Short « Comment éviter les disputes d'argent dans le couple (Amos 3.3) » — style 02, 9:16.
Lot 8 de 4 Shorts (actualité).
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

THEME = {"brand": "Foi et Finances", "title": "Foi et Finances - Disputes d'argent dans le couple", "lang": "fr"}
COLS, ROWS = 3, 15
s.setup(here=HERE, duration=77.63, cols=COLS, rows=ROWS, theme=THEME)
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



L = [0.0, 8.0, 15.3, 19.9, 24.0, 26.9, 29.3, 35.3, 40.7, 45.7, 51.3, 57.2, 66.8, 70.3, 74.4, 74.4]

cam(L[0], SC[0])
sticker(SC[0], 'couple-dos-a-dos', 20, 650, 700, 0.0, rot=-2, instant=True)
headline(SC[0], 280, ['Les disputes', "[d'argent]"], L[0]+0.1, kicker='En couple', hl_t=W("argent", L[0], 0), size=108)
bigword('Cinq habitudes', L[1]-1.2, 1.0, y=1260, size=88)
hit(L[1]-1.2+0.4, 0.9)

cam(L[1], SC[1])
headline(SC[1], 280, ['Le [silence],', 'pas la somme'], L[1]+0.1, kicker='Le vrai problème', hl_t=W("silence", L[1], 0), size=104)
sticker(SC[1], 'baton-soucieux', 60, 650, 340, L[1]+0.3, rot=-2)
tag(SC[1], 70, 1130, 'Les surprises', W("surprises", L[1], 0), '', 40)

cam(L[2], SC[2])
headline(SC[2], 280, ['Avancer', '[ensemble]'], L[2]+0.1, kicker="Livre d'Amos", hl_t=W("Amos", L[2], 0), size=112)
verse = "«&nbsp;Deux hommes marchent-ils ensemble, " + m(0, "sans en être convenus") + " ?&nbsp;»"
verse_block(SC[2], 'Amos 3.3', W('Amos', L[2]), verse, L[3], [W("convenus", L[3], 0)], size=56, ref_label='AMOS 3.3')
sticker(SC[2], "livre-croix-ouvert", 60, 1090, 320, L[2]+0.7, rot=-3)
sticker(SC[2], "croix-verte", 600, 1100, 190, L[3]+3.0, rot=4)

cam(L[4], SC[3])
headline(SC[3], 280, ['Se mettre', "d'[accord]"], L[4]+0.1, kicker='Avancer ensemble', hl_t=W("accord", L[4], 0), size=112)
sticker(SC[3], 'couple-objectif-ensemble', 60, 650, 520, L[4]+0.3, rot=-2)

cam(L[5], SC[4])
headline(SC[4], 280, ['Cinq', '[habitudes]'], L[5]+0.1, kicker='Voici', hl_t=W("habitudes", L[5], 0), size=108)
counter(SC[4], 70, 640, 0, 5, L[5]+0.3, 1.0, ' habitudes', 140)
sticker(SC[4], 'liste-cinq-etapes', 480, 880, 480, L[5]+0.3, rot=-2)

cam(L[6], SC[5])
headline(SC[5], 280, ['Un [rendez-vous]', "d'argent"], L[6]+0.1, kicker='Habitude 1', hl_t=W("rendez", L[6], 0), size=104)
sticker(SC[5], 'couple-rendez-vous-budget', 60, 650, 520, L[6]+0.3, rot=-2)
tag(SC[5], 70, 1130, 'Au calme, sans reproche', W("reproche", L[6], 0), '', 38)
tag(SC[5], 70, 1210, 'Pas en pleine dispute', W("dispute", L[6], 0), 'acc', 36)

cam(L[7], SC[6])
headline(SC[6], 280, ['Tout sur la', '[table]'], L[7]+0.1, kicker='Habitude 2', hl_t=W("table", L[7], 0), size=112)
sticker(SC[6], 'couple-tout-sur-la-table', 60, 650, 520, L[7]+0.3, rot=-2)
tag(SC[6], 70, 1130, 'Revenus, dettes, dépenses', W("dépenses", L[7], 0), '', 36)
tag(SC[6], 70, 1210, 'Plus de secrets', W("secrets", L[7], 0), 'acc', 40)

cam(L[8], SC[7])
headline(SC[7], 280, ['Une somme', '[libre]'], L[8]+0.1, kicker='Habitude 3', hl_t=W("librement", L[8], 0), size=116)
sticker(SC[7], 'couple-somme-libre', 60, 650, 520, L[8]+0.3, rot=-2)
tag(SC[7], 70, 1130, 'Chacun sa petite somme', W("chacun", L[8], 0), '', 38)
tag(SC[7], 70, 1210, 'Sans se justifier', W("justifier", L[8], 0), 'acc', 38)

cam(L[9], SC[8])
headline(SC[8], 280, ['Parler des', '[objectifs]'], L[9]+0.1, kicker='Habitude 4', hl_t=W("objectifs", L[9], 0), size=110)
sticker(SC[8], 'couple-objectif-ensemble', 60, 650, 520, L[9]+0.3, rot=-2)
tag(SC[8], 70, 1130, 'Pas seulement des erreurs', W("erreurs", L[9], 0), '', 36)
tag(SC[8], 70, 1210, 'Où aller ensemble ?', W("ensemble", L[9], 0), 'acc', 38)

cam(L[10], SC[9])
headline(SC[9], 280, ['Une [pause]'], L[10]+0.1, kicker='Habitude 5', hl_t=W("pause", L[10], 0), size=128)
sticker(SC[9], 'couple-pause-respire', 60, 650, 520, L[10]+0.3, rot=-2)
tag(SC[9], 70, 1130, 'Respirez, priez si vous voulez', W("priez", L[10], 0), '', 32)
tag(SC[9], 70, 1210, 'Puis reprenez', W("reprenez", L[10], 0), 'acc', 40)

cam(L[11], SC[10])
headline(SC[10], 280, ['Une [peur]', 'derrière'], L[11]+0.1, kicker='Souvent', hl_t=W("peur", L[11], 0), size=116)
sticker(SC[10], 'baton-tiraille', 60, 650, 340, L[11]+0.3, rot=-2)
tag(SC[10], 70, 1130, 'Manquer, être respecté, porter seul', W("seul", L[11], 0), 'acc', 30)

cam(L[12], SC[11])
headline(SC[11], 280, ['Avancer', '[ensemble]'], L[12]+0.1, kicker='Le but', hl_t=W("ensemble", L[12], 0), size=108)
sticker(SC[11], 'couple-rendez-vous-budget', 60, 650, 480, L[12]+0.3, rot=-2)
tag(SC[11], 70, 1130, 'Pas avoir raison', W("raison", L[12], 0), 'acc', 40)

cam(L[13], SC[12])
headline(SC[12], 300, ['Quelle [habitude]', 'proposer ?'], L[13]+0.1, kicker='À ton tour', hl_t=W("habitude", L[13], 0), size=100)
cta = put(SC[12], 70, 760, CTA, "cta")
blur_in(cta, W("commentaire", L[13]) - 0.4, 14)
sfx("click", W("commentaire", L[13]) - 0.4, 0.8)
tag(SC[12], 70, 900, "Abonne-toi", W("abonne", L[13]), "acc", 48)
sticker(SC[12], "baton-pense", 700, 880, 210, L[13]+0.4, rot=3)

cam(L[15], SC[0])
bigword('Un couple qui avance', W("avance", L[15]), 1.0, y=1260, size=120)
hit(W("avance", L[15]), 0.9)

build(
    chapters=[('01', 'Dispute', 0, 15.3), ('02', 'Verset', 15.3, 26.9), ('03', 'Habitudes', 26.9, 57.2), ('04', 'Action', 57.2, 77.63000000000001)],
    suppress=[(L[3], L[4]-0.1), (W("avance", L[15]), DUR)],
)
