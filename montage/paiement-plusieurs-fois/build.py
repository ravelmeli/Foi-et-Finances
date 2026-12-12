"""Short « Payer en 3 ou 4 fois : 5 réflexes (Romains 13.8) » — style 02, 9:16.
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

THEME = {"brand": "Foi et Finances", "title": "Foi et Finances - Payer en 3 ou 4 fois : 5 réflexes", "lang": "fr"}
COLS, ROWS = 3, 15
s.setup(here=HERE, duration=68.13, cols=COLS, rows=ROWS, theme=THEME)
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



L = [0.0, 11.8, 15.9, 20.5, 25.0, 28.6, 31.0, 37.2, 41.3, 47.6, 52.6, 56.9, 61.3, 65.1, 65.1, 65.1]

cam(L[0], SC[0])
sticker(SC[0], 'baton-paiement-facile', 20, 650, 620, 0.0, rot=-2, instant=True)
headline(SC[0], 280, ['En [plusieurs]', 'fois ?'], L[0]+0.1, kicker='Payer sans frais', hl_t=W("plusieurs", L[0], 0), size=112)
bigword('Cinq réflexes', L[1]-1.2, 1.0, y=1260, size=88)
hit(L[1]-1.2+0.4, 0.9)

cam(L[1], SC[1])
headline(SC[1], 280, ['Pas [anodin]'], L[1]+0.1, kicker='Les règles évoluent', hl_t=W("anodin", L[1], 0), size=124)
sticker(SC[1], 'baton-soucieux', 60, 650, 340, L[1]+0.3, rot=-2)
tag(SC[1], 70, 1130, 'Mieux encadré', W("encadrer", L[1], 0), 'acc', 40)

cam(L[2], SC[2])
headline(SC[2], 280, ['Moins de dettes,', '[plus de liberté]'], L[2]+0.1, kicker='Épître aux Romains', hl_t=W("Romains", L[2], 0), size=96)
verse = "«&nbsp;Ne devez " + m(0, "rien à personne") + ", si ce n'est de vous aimer les uns les autres.&nbsp;»"
verse_block(SC[2], 'Romains 13.8', W('Romains', L[2]), verse, L[3], [W("personne", L[3], 0)], size=54, ref_label='ROMAINS 13.8')
sticker(SC[2], "livre-croix-ouvert", 60, 1090, 320, L[2]+0.7, rot=-3)
sticker(SC[2], "croix-verte", 600, 1100, 190, L[3]+3.0, rot=4)

cam(L[4], SC[3])
headline(SC[3], 280, ['Plus de', '[liberté]'], L[4]+0.1, kicker='Une direction', hl_t=W("liberté", L[4], 0), size=112)
sticker(SC[3], 'baton-serein', 60, 650, 400, L[4]+0.3, rot=-2)
tag(SC[3], 70, 1130, 'Moins de dettes', W("dettes", L[4], 0), 'acc', 40)

cam(L[5], SC[4])
headline(SC[4], 280, ['Cinq', '[réflexes]'], L[5]+0.1, kicker='Voici', hl_t=W("réflexes", L[5], 0), size=108)
counter(SC[4], 70, 640, 0, 5, L[5]+0.3, 1.0, ' réflexes', 140)
sticker(SC[4], 'liste-cinq-etapes', 480, 880, 480, L[5]+0.3, rot=-2)

cam(L[6], SC[5])
headline(SC[5], 280, ['Toujours', 'une [dette]'], L[6]+0.1, kicker='Réflexe 1', hl_t=W("dette", L[6], 0), size=108)
sticker(SC[5], 'baton-dette-cachee-etalee', 60, 650, 460, L[6]+0.3, rot=-2)
tag(SC[5], 70, 1130, 'Tu paies plus tard', W("tard", L[6], 0), '', 40)
tag(SC[5], 70, 1210, "Ce que tu n'as pas aujourd'hui", W("aujourd", L[6], 0), 'acc', 30)

cam(L[7], SC[6])
headline(SC[6], 280, ['[Additionne]', 'tout'], L[7]+0.1, kicker='Réflexe 2', hl_t=W("additionne", L[7], 0), size=108)
sticker(SC[6], 'baton-additionne-echeances', 60, 650, 400, L[7]+0.3, rot=-2)
tag(SC[6], 70, 1130, 'Toutes les échéances', W("échéances", L[7], 0), '', 40)
tag(SC[6], 70, 1210, 'Sur tous les sites', W("sites", L[7], 0), 'acc', 38)

cam(L[8], SC[7])
headline(SC[7], 280, ['Le test du', '[comptant]'], L[8]+0.1, kicker='Réflexe 3', hl_t=W("tout", L[8], 0), size=108)
sticker(SC[7], 'baton-test-payer-comptant', 60, 650, 400, L[8]+0.3, rot=-2)
tag(SC[7], 70, 1130, 'Si la réponse est non', W("non", L[8], 0), '', 38)
tag(SC[7], 70, 1210, 'Attends', W("attends", L[8], 0), 'acc', 44)

cam(L[9], SC[8])
headline(SC[8], 280, ['Ton [budget]', 'du mois'], L[9]+0.1, kicker='Réflexe 4', hl_t=W("budget", L[9], 0), size=108)
sticker(SC[8], 'baton-budget-du-mois', 60, 650, 400, L[9]+0.3, rot=-2)
tag(SC[8], 70, 1130, 'Chaque prélèvement', W("prélèvement", L[9], 0), '', 38)
tag(SC[8], 70, 1210, 'Pas celui que tu espères', W("espères", L[9], 0), 'acc', 34)

cam(L[10], SC[9])
headline(SC[9], 280, ['Un seul achat', '[étalé]'], L[10]+0.1, kicker='Réflexe 5', hl_t=W("étalé", L[10], 0), size=100)
sticker(SC[9], 'baton-un-seul-achat', 60, 650, 340, L[10]+0.3, rot=-2)
tag(SC[9], 70, 1130, 'Jamais pour un coup de cœur', W("cœur", L[10], 0), 'acc', 34)

cam(L[11], SC[10])
headline(SC[10], 280, ['Un petit cadeau', '[comptant]'], L[11]+0.1, kicker='Mieux vaut', hl_t=W("comptant", L[11], 0), size=98)
sticker(SC[10], 'baton-serein', 60, 650, 400, L[11]+0.3, rot=-2)
tag(SC[10], 70, 1130, "Plutôt qu'un poids sur plusieurs mois", W("pèse", L[11], 0), 'acc', 30)

cam(L[12], SC[11])
headline(SC[11], 300, ['Combien', "d'achats [étalés] ?"], L[12]+0.1, kicker='À ton tour', hl_t=W("étalés", L[12], 0), size=96)
cta = put(SC[11], 70, 760, CTA, "cta")
blur_in(cta, W("commentaire", L[12]) - 0.4, 14)
sfx("click", W("commentaire", L[12]) - 0.4, 0.8)
tag(SC[11], 70, 900, "Abonne-toi", W("abonne", L[12]), "acc", 48)
sticker(SC[11], "baton-pense", 700, 880, 210, L[12]+0.4, rot=3)

cam(L[15], SC[0])
bigword('Ton budget de demain', W("demain", L[15]), 1.0, y=1260, size=120)
hit(W("demain", L[15]), 0.9)

build(
    chapters=[('01', 'Piège', 0, 15.9), ('02', 'Verset', 15.9, 28.6), ('03', 'Réflexes', 28.6, 56.9), ('04', 'Action', 56.9, 68.13000000000001)],
    suppress=[(L[3], L[4]-0.1), (W("demain", L[15]), DUR)],
)
