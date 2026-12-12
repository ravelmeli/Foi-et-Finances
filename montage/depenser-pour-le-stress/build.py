"""Short « Comment éviter de dépenser pour calmer son stress (1 Pierre 5.7) » — style 02, 9:16.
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

THEME = {"brand": "Foi et Finances", "title": "Foi et Finances - Dépenser pour calmer son stress", "lang": "fr"}
COLS, ROWS = 3, 15
s.setup(here=HERE, duration=81.43, cols=COLS, rows=ROWS, theme=THEME)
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



L = [0.0, 15.5, 20.4, 25.9, 30.1, 34.4, 36.7, 42.5, 49.6, 56.8, 63.4, 68.0, 74.9, 78.4, 78.4, 78.4]

cam(L[0], SC[0])
sticker(SC[0], 'baton-stress-sacs', 20, 650, 680, 0.0, rot=-2, instant=True)
headline(SC[0], 280, ['Dépenser pour', '[se soulager]'], L[0]+0.1, kicker='Journée difficile', hl_t=W("soulage", L[0], 0), size=96)
bigword('Cinq gestes', L[1]-1.2, 1.0, y=1260, size=88)
hit(L[1]-1.2+0.4, 0.9)

cam(L[1], SC[1])
headline(SC[1], 280, ['Une [émotion]'], L[1]+0.1, kicker='Pas un manque de caractère', hl_t=W("émotion", L[1], 0), size=112)
sticker(SC[1], 'baton-soucieux', 60, 650, 340, L[1]+0.3, rot=-2)
tag(SC[1], 70, 1130, 'Elle cherche une sortie', W("sortie", L[1], 0), 'acc', 36)

cam(L[2], SC[2])
headline(SC[2], 280, ['Déposer', '[tes soucis]'], L[2]+0.1, kicker='Première lettre de Pierre', hl_t=W("Pierre", L[2], 0), size=108)
verse = "«&nbsp;" + m(0, "Déchargez-vous sur lui de tous vos soucis") + ", car lui-même prend soin de vous.&nbsp;»"
verse_block(SC[2], '1 Pierre 5.7', W('Pierre', L[2]), verse, L[3], [W("soucis", L[3], 0)], size=56, ref_label='1 PIERRE 5.7')
sticker(SC[2], "livre-croix-ouvert", 60, 1090, 320, L[2]+0.7, rot=-3)
sticker(SC[2], "croix-verte", 600, 1100, 190, L[3]+3.0, rot=4)

cam(L[4], SC[3])
headline(SC[3], 280, ['Là où ça', '[dure]'], L[4]+0.1, kicker='Le soulagement', hl_t=W("dure", L[4], 0), size=116)
sticker(SC[3], 'baton-paix-priere', 60, 650, 420, L[4]+0.3, rot=-2)

cam(L[5], SC[4])
headline(SC[4], 280, ['Cinq', '[gestes]'], L[5]+0.1, kicker='Voici', hl_t=W("gestes", L[5], 0), size=108)
counter(SC[4], 70, 640, 0, 5, L[5]+0.3, 1.0, ' gestes', 140)
sticker(SC[4], 'liste-cinq-etapes', 480, 880, 480, L[5]+0.3, rot=-2)

cam(L[6], SC[5])
headline(SC[5], 280, ['Repère ton', '[déclencheur]'], L[6]+0.1, kicker='Geste 1', hl_t=W("déclencheur", L[6], 0), size=100)
sticker(SC[5], 'baton-declencheur-note', 60, 650, 440, L[6]+0.3, rot=-2)
tag(SC[5], 70, 1130, 'Fatigue, dispute, ennui', W("ennui", L[6], 0), '', 36)
tag(SC[5], 70, 1210, 'Solitude, mauvaise journée', W("journée", L[6], 0), 'acc', 32)

cam(L[7], SC[6])
headline(SC[6], 280, ['[Nomme]', 'ce que tu ressens'], L[7]+0.1, kicker='Geste 2', hl_t=W("nomme", L[7], 0), size=100)
sticker(SC[6], 'baton-nomme-emotion', 60, 650, 420, L[7]+0.3, rot=-2)
tag(SC[6], 70, 1130, '« Je suis stressé »', W("stressé", L[7], 0), 'acc', 40)

cam(L[8], SC[7])
headline(SC[7], 280, ['Une alternative', '[gratuite]'], L[8]+0.1, kicker='Geste 3', hl_t=W("gratuite", L[8], 0), size=100)
sticker(SC[7], 'baton-marche-gratuite', 60, 650, 420, L[8]+0.3, rot=-2)
tag(SC[7], 70, 1130, 'Une marche, un appel', W("appel", L[8], 0), '', 38)
tag(SC[7], 70, 1210, 'Une prière, un silence', W("silence", L[8], 0), 'acc', 36)

cam(L[9], SC[8])
headline(SC[8], 280, ['Mets de la', '[distance]'], L[9]+0.1, kicker='Geste 4', hl_t=W("distance", L[9], 0), size=108)
sticker(SC[8], 'baton-telephone-distance', 60, 650, 400, L[9]+0.3, rot=-2)
tag(SC[8], 70, 1130, 'Retire les applications', W("applications", L[9], 0), '', 36)
tag(SC[8], 70, 1210, 'Ou attends une nuit', W("nuit", L[9], 0), 'acc', 38)

cam(L[10], SC[9])
headline(SC[9], 280, ['Un petit', '[plaisir] prévu'], L[10]+0.1, kicker='Geste 5', hl_t=W("plaisir", L[10], 0), size=100)
sticker(SC[9], 'baton-serein', 60, 650, 400, L[10]+0.3, rot=-2)
tag(SC[9], 70, 1130, "Décidé à l'avance", W("avance", L[10], 0), '', 38)
tag(SC[9], 70, 1210, 'Pour ne pas te priver', W("priver", L[10], 0), 'acc', 36)

cam(L[11], SC[10])
headline(SC[10], 280, ['En [parler]'], L[11]+0.1, kicker='Si ça revient souvent', hl_t=W("parle", L[11], 0), size=124)
sticker(SC[10], 'baton-mains-tendues', 60, 650, 420, L[11]+0.3, rot=-2)
tag(SC[10], 70, 1130, 'Une personne de confiance', W("confiance", L[11], 0), '', 34)
tag(SC[10], 70, 1210, "Le stress mérite d'être écouté", W("écouté", L[11], 0), 'acc', 30)

cam(L[12], SC[11])
headline(SC[11], 300, ['Quel est ton', '[déclencheur] ?'], L[12]+0.1, kicker='À ton tour', hl_t=W("déclencheur", L[12], 0), size=96)
cta = put(SC[11], 70, 760, CTA, "cta")
blur_in(cta, W("commentaire", L[12]) - 0.4, 14)
sfx("click", W("commentaire", L[12]) - 0.4, 0.8)
tag(SC[11], 70, 900, "Abonne-toi", W("abonne", L[12]), "acc", 48)
sticker(SC[11], "baton-pense", 700, 880, 210, L[12]+0.4, rot=3)

cam(L[15], SC[0])
bigword('Un souci déposé', W("acheté", L[15]), 1.0, y=1260, size=120)
hit(W("acheté", L[15]), 0.9)

build(
    chapters=[('01', 'Stress', 0, 20.4), ('02', 'Verset', 20.4, 34.4), ('03', 'Gestes', 34.4, 68.0), ('04', 'Action', 68.0, 81.43)],
    suppress=[(L[3], L[4]-0.1), (W("acheté", L[15]), DUR)],
)
