"""Short « Que faire avec une rentrée d'argent inattendue ? » (Proverbes 21.20) — style 02, 9:16.
Lot 7 de 4 Shorts (banque).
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

THEME = {"brand": "Foi et Finances", "title": "Foi et Finances - Que faire avec une rentrée d'argent inattendue ?", "lang": "fr"}
COLS, ROWS = 3, 15
s.setup(here=HERE, duration=74.29, cols=COLS, rows=ROWS, theme=THEME)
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



L = [0.0, 5.8, 9.9, 15.6, 21.0, 27.1, 31.2, 33.3, 37.9, 42.7, 47.4, 53.4, 59.3, 63.3, 67.3, 70.7]

cam(L[0], SC[0])
sticker(SC[0], 'baton-enveloppe-surprise', 20, 650, 560, 0.0, rot=-2, instant=True)
headline(SC[0], 280, ['Une rentrée', '[inattendue]'], L[0]+0.1, kicker="Qu'en faire ?", hl_t=W("attendais", 0.0, 0), size=104)
bigword('Une petite règle', L[1]+0.6, 1.0, y=1260, size=88)
hit(L[1]+0.6+0.4, 0.9)

cam(L[2], SC[1])
headline(SC[1], 280, ['Tout [dépenser]', 'tout de suite ?'], L[2]+0.1, kicker="L'envie", hl_t=W("dépenser", L[2], 0), size=100)
sticker(SC[1], 'baton-tiraille', 60, 650, 340, L[2]+0.3, rot=-2)
tag(SC[1], 70, 1130, 'Un mois plus tard…', W("mois", L[2], 0), '', 40)
tag(SC[1], 70, 1210, 'Il ne reste plus rien', W("reste", L[2], 0), 'acc', 40)

cam(L[3], SC[2])
headline(SC[2], 280, ['Un [trésor]', 'gardé'], L[3]+0.1, kicker='Livre des Proverbes', hl_t=W("Proverbes", L[3], 0), size=112)
verse = "«&nbsp;Il y a dans la demeure du sage " + m(0, "des trésors précieux et de l'huile") + ", mais " + m(1, "l'homme insensé les engloutit") + ".&nbsp;»"
verse_block(SC[2], 'Proverbes 21.20', W("Proverbes", L[3]), verse, L[4], [W("trésors", L[4], 0), W("insensé", L[4], 0)], size=50, ref_label='PROVERBES 21.20')
sticker(SC[2], "livre-croix-ouvert", 60, 1090, 320, L[3]+0.7, rot=-3)
sticker(SC[2], "croix-verte", 600, 1100, 190, L[4]+3.0, rot=4)

cam(L[5], SC[3])
headline(SC[3], 280, ['Le sage garde', 'une [réserve]'], L[5]+0.1, kicker='Proverbes 21.20', hl_t=W("réserve", L[5], 0), size=100)
sticker(SC[3], 'bocal-reserve-imprevus', 60, 650, 380, L[5]+0.3, rot=-2)
tag(SC[3], 70, 1130, 'Le sage : une réserve', W("sage", L[5], 0), '', 38)
tag(SC[3], 70, 1210, "L'insensé : tout ce qui entre", W("entre", L[5], 0), 'acc', 34)

cam(L[6], SC[4])
headline(SC[4], 280, ['Cinq [étapes]'], L[6]+0.1, kicker='Voici', hl_t=W("étapes", L[6], 0), size=124)
counter(SC[4], 70, 640, 0, 5, L[6]+0.3, 1.0, ' étapes', 140)
sticker(SC[4], 'liste-cinq-etapes', 480, 880, 480, L[6]+0.3, rot=-2)

cam(L[7], SC[5])
headline(SC[5], 280, ['[Respire],', "n'achète rien"], L[7]+0.1, kicker='Étape 1', hl_t=W("respire", L[7], 0), size=112)
sticker(SC[5], 'baton-respire-attend', 60, 650, 380, L[7]+0.3, rot=-2)
tag(SC[5], 70, 1130, "Rien aujourd'hui", W("aujourd", L[7], 0), '', 40)
tag(SC[5], 70, 1210, 'Vingt-quatre heures', W("heures", L[7], 0), 'acc', 40)

cam(L[8], SC[6])
headline(SC[6], 280, ["L'[essentiel]", "d'abord"], L[8]+0.1, kicker='Étape 2', hl_t=W("essentiel", L[8], 0), size=116)
sticker(SC[6], 'baton-paie-essentiel', 60, 650, 400, L[8]+0.3, rot=-2)
tag(SC[6], 70, 1130, 'Une facture en retard', W("retard", L[8], 0), '', 38)
tag(SC[6], 70, 1210, 'Une dette qui coûte cher', W("cher", L[8], 0), 'acc', 36)

cam(L[9], SC[7])
headline(SC[7], 280, ['Une [réserve]', "pour l'imprévu"], L[9]+0.1, kicker='Étape 3', hl_t=W("part", L[9], 0), size=100)
sticker(SC[7], 'bocal-reserve-imprevus', 60, 650, 380, L[9]+0.3, rot=-2)
tag(SC[7], 70, 1130, 'La part qui protège le plus longtemps', W("longtemps", L[9], 0), 'acc', 28)

cam(L[10], SC[8])
headline(SC[8], 280, ['[Donner],', 'si tu le souhaites'], L[10]+0.1, kicker='Étape 4', hl_t=W("donne", L[10], 0), size=96)
sticker(SC[8], 'baton-donne-reconnaissant', 60, 650, 460, L[10]+0.3, rot=-2)
tag(SC[8], 70, 1150, 'Par reconnaissance', W("reconnaissance", L[10], 0), '', 40)
tag(SC[8], 70, 1230, "Bénir quelqu'un d'autre", W("bénir", L[10], 0), 'acc', 36)

cam(L[11], SC[9])
headline(SC[9], 280, ['Un [plaisir]', 'prévu'], L[11]+0.1, kicker='Étape 5', hl_t=W("plaisir", L[11], 0), size=120)
sticker(SC[9], 'baton-plaisir-prevu', 60, 650, 400, L[11]+0.3, rot=-2)
tag(SC[9], 70, 1130, "Décidé à l'avance", W("avance", L[11], 0), '', 40)
tag(SC[9], 70, 1210, 'Un plaisir prévu se savoure', W("savoure", L[11], 0), 'acc', 34)

cam(L[12], SC[10])
headline(SC[10], 280, ['Décider [avant]', 'de dépenser'], L[12]+0.1, kicker='La règle', hl_t=W("avant", L[12], 0), size=108)
sticker(SC[10], 'baton-serein', 60, 650, 340, L[12]+0.3, rot=-2)
tag(SC[10], 70, 1130, 'Pas après', W("après", L[12], 0), 'acc', 48)

cam(L[13], SC[11])
headline(SC[11], 280, ['Adapte à', '[ta situation]'], L[13]+0.1, kicker='Aucune obligation', hl_t=W("adapte", L[13], 0), size=104)
sticker(SC[11], 'baton-pense', 60, 650, 300, L[13]+0.3, rot=-2)
tag(SC[11], 70, 1050, "Rien n'est une obligation précise", W("obligation", L[13], 0), 'acc', 30)

cam(L[14], SC[12])
headline(SC[12], 300, ['Que ferais-tu', 'en [premier] ?'], L[14]+0.1, kicker='À ton tour', hl_t=W("premier", L[14], 0), size=100)
cta = put(SC[12], 70, 760, CTA, "cta")
blur_in(cta, W("commentaire", L[14]) - 0.4, 14)
sfx("click", W("commentaire", L[14]) - 0.4, 0.8)
tag(SC[12], 70, 900, "Abonne-toi", W("abonne", L[14]), "acc", 48)
sticker(SC[12], "baton-pense", 700, 880, 210, L[14]+0.4, rot=3)

cam(L[15], SC[0])
bigword('Un plan', W("plan", L[15]), 1.0, y=1260, size=120)
hit(W("plan", L[15]), 0.9)

build(
    chapters=[('01', 'Piège', 0, 15.6), ('02', 'Verset', 15.6, 31.2), ('03', 'Étapes', 31.2, 63.3), ('04', 'Action', 63.3, 76)],
    suppress=[(L[4], L[5]-0.1), (W("plan", L[15]), DUR)],
)
