"""Short « Les prix montent, les aides stagnent (Proverbes 27.23) » — style 02, 9:16.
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

THEME = {"brand": "Foi et Finances", "title": "Foi et Finances - Les prix montent, les aides stagnent", "lang": "fr"}
COLS, ROWS = 3, 15
s.setup(here=HERE, duration=69.73, cols=COLS, rows=ROWS, theme=THEME)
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



L = [0.0, 10.1, 15.0, 19.6, 23.5, 28.2, 30.4, 34.7, 40.0, 46.1, 50.7, 56.8, 62.9, 67.2, 67.2, 67.2]

cam(L[0], SC[0])
sticker(SC[0], 'baton-prix-qui-montent', 20, 650, 640, 0.0, rot=-2, instant=True)
headline(SC[0], 280, ['Les prix', '[montent]'], L[0]+0.1, kicker='Le budget se serre', hl_t=W("remontent", L[0], 0), size=112)
bigword('Cinq gestes', L[1]-1.2, 1.0, y=1260, size=88)
hit(L[1]-1.2+0.4, 0.9)

cam(L[1], SC[1])
headline(SC[1], 280, ['Reprends [la main]'], L[1]+0.1, kicker='Pas de coupable', hl_t=W("main", L[1], 0), size=104)
sticker(SC[1], 'baton-soucieux', 60, 650, 340, L[1]+0.3, rot=-2)
tag(SC[1], 70, 1130, 'Sur ce que tu contrôles', W("contrôles", L[1], 0), 'acc', 38)

cam(L[2], SC[2])
headline(SC[2], 280, ['Regarde ta', '[situation]'], L[2]+0.1, kicker='Livre des Proverbes', hl_t=W("Proverbes", L[2], 0), size=110)
verse = "«&nbsp;Connais bien " + m(0, "l'état de tes brebis") + ", donne tes soins à tes troupeaux.&nbsp;»"
verse_block(SC[2], 'Proverbes 27.23', W('Proverbes', L[2]), verse, L[3], [W("brebis", L[3], 0)], size=54, ref_label='PROVERBES 27.23')
sticker(SC[2], "livre-croix-ouvert", 60, 1090, 320, L[2]+0.7, rot=-3)
sticker(SC[2], "croix-verte", 600, 1100, 190, L[3]+3.0, rot=4)

cam(L[4], SC[3])
headline(SC[3], 280, ['Regarde en', '[face]'], L[4]+0.1, kicker='Avant de décider', hl_t=W("face", L[4], 0), size=112)
sticker(SC[3], 'baton-regarde-budget', 60, 650, 420, L[4]+0.3, rot=-2)
tag(SC[3], 70, 1130, "Ta situation, telle qu'elle est", W("décider", L[4], 0), 'acc', 34)

cam(L[5], SC[4])
headline(SC[4], 280, ['Cinq [gestes]'], L[5]+0.1, kicker='Voici', hl_t=W("gestes", L[5], 0), size=108)
counter(SC[4], 70, 640, 0, 5, L[5]+0.3, 1.0, ' gestes', 140)
sticker(SC[4], 'liste-cinq-etapes', 480, 880, 480, L[5]+0.3, rot=-2)

cam(L[6], SC[5])
headline(SC[5], 280, ['Relis ton', '[budget]'], L[6]+0.1, kicker='Geste 1', hl_t=W("budget", L[6], 0), size=110)
sticker(SC[5], 'baton-regarde-budget', 60, 650, 420, L[6]+0.3, rot=-2)
tag(SC[5], 70, 1130, "Les prix d'aujourd'hui", W("aujourd", L[6], 0), '', 40)
tag(SC[5], 70, 1210, "Pas ceux d'il y a un an", W("an", L[6], 0), 'acc', 34)

cam(L[7], SC[6])
headline(SC[6], 280, ["L'[essentiel]", "d'abord"], L[7]+0.1, kicker='Geste 2', hl_t=W("essentiel", L[7], 0), size=108)
sticker(SC[6], 'panier-essentiel', 60, 650, 420, L[7]+0.3, rot=-2)
tag(SC[6], 70, 1130, 'Logement, nourriture', W("nourriture", L[7], 0), '', 38)
tag(SC[6], 70, 1210, 'Énergie, transport', W("transport", L[7], 0), 'acc', 38)

cam(L[8], SC[7])
headline(SC[7], 280, ['Les petites', '[dépenses]'], L[8]+0.1, kicker='Geste 3', hl_t=W("dépenses", L[8], 0), size=108)
sticker(SC[7], 'baton-petites-depenses', 60, 650, 420, L[8]+0.3, rot=-2)
tag(SC[7], 70, 1130, 'Abonnements, livraisons', W("livraisons", L[8], 0), '', 36)
tag(SC[7], 70, 1210, "Achats d'impulsion", W("impulsion", L[8], 0), 'acc', 36)

cam(L[9], SC[8])
headline(SC[8], 280, ['Tes [droits]'], L[9]+0.1, kicker='Geste 4', hl_t=W("droits", L[9], 0), size=124)
sticker(SC[8], 'baton-droits-demarche', 60, 650, 400, L[9]+0.3, rot=-2)
tag(SC[8], 70, 1130, 'Vérifie tes aides', W("aides", L[9], 0), '', 40)
tag(SC[8], 70, 1210, 'Des démarches jamais faites', W("démarches", L[9], 0), 'acc', 32)

cam(L[10], SC[9])
headline(SC[9], 280, ['Parles-en', '[tôt]'], L[10]+0.1, kicker='Geste 5', hl_t=W("tôt", L[10], 0), size=116)
sticker(SC[9], 'baton-demande-aide', 60, 650, 440, L[10]+0.3, rot=-2)
tag(SC[9], 70, 1130, 'Un conseiller en budget', W("conseiller", L[10], 0), '', 38)
tag(SC[9], 70, 1210, "Avant de t'endetter", W("endetter", L[10], 0), 'acc', 36)

cam(L[11], SC[10])
headline(SC[10], 280, ['Un pas', '[à la fois]'], L[11]+0.1, kicker='Demande la sagesse', hl_t=W("sagesse", L[11], 0), size=104)
sticker(SC[10], 'baton-priere', 60, 650, 360, L[11]+0.3, rot=-2)
tag(SC[10], 70, 1130, 'Sans chemin facile promis', W("promet", L[11], 0), 'acc', 34)

cam(L[12], SC[11])
headline(SC[11], 300, ['Quel [poste]', 'a grossi ?'], L[12]+0.1, kicker='À ton tour', hl_t=W("poste", L[12], 0), size=100)
cta = put(SC[11], 70, 760, CTA, "cta")
blur_in(cta, W("commentaire", L[12]) - 0.4, 14)
sfx("click", W("commentaire", L[12]) - 0.4, 0.8)
tag(SC[11], 70, 900, "Abonne-toi", W("abonne", L[12]), "acc", 48)
sticker(SC[11], "baton-pense", 700, 880, 210, L[12]+0.4, rot=3)

cam(L[15], SC[0])
bigword('Connais ton budget', W("connais", L[15]), 1.0, y=1260, size=120)
hit(W("connais", L[15]), 0.9)

build(
    chapters=[('01', 'Constat', 0, 15.0), ('02', 'Verset', 15.0, 28.2), ('03', 'Gestes', 28.2, 56.8), ('04', 'Action', 56.8, 69.73)],
    suppress=[(L[3], L[4]-0.1), (W("connais", L[15]), DUR)],
)
