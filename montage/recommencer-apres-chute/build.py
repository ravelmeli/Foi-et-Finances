"""Short « Comment recommencer après une chute financière (Proverbes 24.16) » — style 02, 9:16.
Lot 11 de 4 Shorts (banque).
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

THEME = {"brand": "Foi et Finances", "title": "Foi et Finances - Recommencer après une chute", "lang": "fr"}
COLS, ROWS = 3, 15
s.setup(here=HERE, duration=63.07, cols=COLS, rows=ROWS, theme=THEME)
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



L = [0.0, 8.9, 12.8, 17.5, 20.1, 23.5, 25.8, 30.8, 36.3, 42.1, 47.2, 52.7, 55.8, 60.0, 60.0, 60.0]

cam(L[0], SC[0])
sticker(SC[0], 'baton-chute-papiers', 20, 650, 600, 0.0, rot=-2, instant=True)
headline(SC[0], 280, ['Tout', '[recommencer]'], L[0]+0.1, kicker='Après une chute', hl_t=W("recommencer", L[0], 0), size=100)
bigword('Cinq étapes', L[1]-1.2, 1.0, y=1260, size=88)
hit(L[1]-1.2+0.4, 0.9)

cam(L[1], SC[1])
headline(SC[1], 280, ['Tomber,', 'pas [la fin]'], L[1]+0.1, kicker="Tu n'es pas fini", hl_t=W("fin", L[1], 0), size=108)
sticker(SC[1], 'baton-soucieux', 60, 650, 340, L[1]+0.3, rot=-2)
tag(SC[1], 70, 1130, 'Ce que tu fais ensuite', W("ensuite", L[1], 0), 'acc', 38)

cam(L[2], SC[2])
headline(SC[2], 280, ['Se', '[relever]'], L[2]+0.1, kicker='Livre des Proverbes', hl_t=W("Proverbes", L[2], 0), size=124)
verse = "«&nbsp;Sept fois le juste tombe, et " + m(0, "il se relève") + ".&nbsp;»"
verse_block(SC[2], 'Proverbes 24.16', W('Proverbes', L[2]), verse, L[3], [W("relève", L[3], 0)], size=64, ref_label='PROVERBES 24.16')
sticker(SC[2], "livre-croix-ouvert", 60, 1090, 320, L[2]+0.7, rot=-3)
sticker(SC[2], "croix-verte", 600, 1100, 190, L[3]+3.0, rot=4)

cam(L[4], SC[3])
headline(SC[3], 280, ['Une [décision]', 'qui commence petit'], L[4]+0.1, kicker='Se relever', hl_t=W("décision", L[4], 0), size=96)
sticker(SC[3], 'baton-premier-pas', 60, 650, 460, L[4]+0.3, rot=-2)

cam(L[5], SC[4])
headline(SC[4], 280, ['Cinq', '[étapes]'], L[5]+0.1, kicker='Voici', hl_t=W("étapes", L[5], 0), size=108)
counter(SC[4], 70, 640, 0, 5, L[5]+0.3, 1.0, ' étapes', 140)
sticker(SC[4], 'liste-cinq-etapes', 480, 880, 480, L[5]+0.3, rot=-2)

cam(L[6], SC[5])
headline(SC[5], 280, ['Regarde ta', '[situation]'], L[6]+0.1, kicker='Étape 1', hl_t=W("situation", L[6], 0), size=108)
sticker(SC[5], 'baton-regarde-situation', 60, 650, 460, L[6]+0.3, rot=-2)
tag(SC[5], 70, 1130, 'Note ce que tu dois', W("dois", L[6], 0), 'acc', 38)

cam(L[7], SC[6])
headline(SC[6], 280, ['Demande de', "l'[aide]"], L[7]+0.1, kicker='Étape 2', hl_t=W("aide", L[7], 0), size=112)
sticker(SC[6], 'baton-aide-conseiller', 60, 650, 520, L[7]+0.3, rot=-2)
tag(SC[6], 70, 1130, 'Conseiller, association', W("association", L[7], 0), '', 36)
tag(SC[6], 70, 1210, 'Professionnel qualifié', W("qualifié", L[7], 0), 'acc', 36)

cam(L[8], SC[7])
headline(SC[7], 280, ['Assume,', 'sans [honte]'], L[8]+0.1, kicker='Étape 3', hl_t=W("honte", L[8], 0), size=112)
sticker(SC[7], 'baton-assume-sans-honte', 60, 650, 400, L[8]+0.3, rot=-2)
tag(SC[7], 70, 1130, 'La responsabilité construit', W("construit", L[8], 0), '', 34)
tag(SC[7], 70, 1210, 'La honte paralyse', W("paralyse", L[8], 0), 'acc', 38)

cam(L[9], SC[8])
headline(SC[8], 280, ['Un tout petit', '[premier pas]'], L[9]+0.1, kicker='Étape 4', hl_t=W("premier", L[9], 0), size=100)
sticker(SC[8], 'baton-premier-pas', 60, 650, 460, L[9]+0.3, rot=-2)
tag(SC[8], 70, 1130, 'Un budget simple', W("budget", L[9], 0), 'acc', 40)

cam(L[10], SC[9])
headline(SC[9], 280, ['Reconstruis', '[lentement]'], L[10]+0.1, kicker='Étape 5', hl_t=W("lentement", L[10], 0), size=100)
sticker(SC[9], 'baton-reconstruit-briques', 60, 650, 480, L[10]+0.3, rot=-2)
tag(SC[9], 70, 1130, 'Pas de raccourci', W("raccourci", L[10], 0), '', 38)
tag(SC[9], 70, 1210, "Pas d'offre miracle", W("miracle", L[10], 0), 'acc', 38)

cam(L[11], SC[10])
headline(SC[10], 280, ['De petites', '[décisions]'], L[11]+0.1, kicker='La reconstruction', hl_t=W("décisions", L[11], 0), size=108)
sticker(SC[10], 'baton-reconstruit-briques', 60, 650, 480, L[11]+0.3, rot=-2)
tag(SC[10], 70, 1130, 'Fidèles, une à la fois', W("fidèles", L[11], 0), 'acc', 36)

cam(L[12], SC[11])
headline(SC[11], 300, ['Ta première', '[étape] ?'], L[12]+0.1, kicker='À ton tour', hl_t=W("étape", L[12], 0), size=112)
cta = put(SC[11], 70, 760, CTA, "cta")
blur_in(cta, W("commentaire", L[12]) - 0.4, 14)
sfx("click", W("commentaire", L[12]) - 0.4, 0.8)
tag(SC[11], 70, 900, "Abonne-toi", W("abonne", L[12]), "acc", 48)
sticker(SC[11], "baton-pense", 700, 880, 210, L[12]+0.4, rot=3)

cam(L[15], SC[0])
bigword('On peut recommencer', W("recommencer", L[15]), 1.0, y=1260, size=120)
hit(W("recommencer", L[15]), 0.9)

build(
    chapters=[('01', 'Chute', 0, 12.8), ('02', 'Verset', 12.8, 23.5), ('03', 'Étapes', 23.5, 52.7), ('04', 'Action', 52.7, 63.07)],
    suppress=[(L[3], L[4]-0.1), (W("recommencer", L[15]), DUR)],
)
