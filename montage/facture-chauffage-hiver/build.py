"""Short « Facture de chauffage, 5 gestes et une démarche (Proverbes 24.3) » — style 02, 9:16.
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

THEME = {"brand": "Foi et Finances", "title": "Foi et Finances - Facture de chauffage : 5 gestes", "lang": "fr"}
COLS, ROWS = 3, 15
s.setup(here=HERE, duration=68.09, cols=COLS, rows=ROWS, theme=THEME)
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



L = [0.0, 11.8, 16.4, 22.2, 26.6, 29.7, 31.8, 35.4, 40.5, 45.1, 48.6, 52.7, 58.5, 61.7, 65.2, 65.2]

cam(L[0], SC[0])
sticker(SC[0], 'baton-froid-facture', 20, 650, 600, 0.0, rot=-2, instant=True)
headline(SC[0], 280, ['La facture de', '[chauffage]'], L[0]+0.1, kicker='Il fait froid', hl_t=W("chauffage", L[0], 0), size=108)
bigword('Cinq gestes', L[1]-1.2, 1.0, y=1260, size=88)
hit(L[1]-1.2+0.4, 0.9)

cam(L[1], SC[1])
headline(SC[1], 280, ['Avoir [froid],', 'pas une économie'], L[1]+0.1, kicker='Attention', hl_t=W("froid", L[1], 0), size=100)
sticker(SC[1], 'baton-soucieux', 60, 650, 340, L[1]+0.3, rot=-2)
tag(SC[1], 70, 1130, 'Un signal pour agir', W("signal", L[1], 0), 'acc', 38)

cam(L[2], SC[2])
headline(SC[2], 280, ['La [sagesse]', 'bâtit la maison'], L[2]+0.1, kicker='Livre des Proverbes', hl_t=W("Proverbes", L[2], 0), size=100)
verse = "«&nbsp;C'est par la " + m(0, "sagesse") + " qu'une maison s'élève, et par l'intelligence qu'elle s'affermit.&nbsp;»"
verse_block(SC[2], 'Proverbes 24.3', W('Proverbes', L[2]), verse, L[3], [W("sagesse", L[3], 0)], size=56, ref_label='PROVERBES 24.3')
sticker(SC[2], "livre-croix-ouvert", 60, 1090, 320, L[2]+0.7, rot=-3)
sticker(SC[2], "croix-verte", 600, 1100, 190, L[3]+3.0, rot=4)

cam(L[4], SC[3])
headline(SC[3], 280, ['Une maison', '[économe]'], L[4]+0.1, kicker='Prendre soin', hl_t=W("économe", L[4], 0), size=112)
sticker(SC[3], 'maison-chaleureuse', 60, 650, 460, L[4]+0.3, rot=-2)

cam(L[5], SC[4])
headline(SC[4], 280, ['Cinq', '[gestes]'], L[5]+0.1, kicker='Voici', hl_t=W("gestes", L[5], 0), size=108)
counter(SC[4], 70, 640, 0, 5, L[5]+0.3, 1.0, ' gestes', 140)
sticker(SC[4], 'liste-cinq-etapes', 480, 880, 480, L[5]+0.3, rot=-2)

cam(L[6], SC[5])
headline(SC[5], 280, ['Suis ta', '[consommation]'], L[6]+0.1, kicker='Geste 1', hl_t=W("consommation", L[6], 0), size=92)
sticker(SC[5], 'baton-suit-conso', 60, 650, 420, L[6]+0.3, rot=-2)
tag(SC[5], 70, 1130, 'Pas seulement à la facture', W("facture", L[6], 0), 'acc', 36)

cam(L[7], SC[6])
headline(SC[6], 280, ['Baisse la', '[température]'], L[7]+0.1, kicker='Geste 2', hl_t=W("température", L[7], 0), size=96)
sticker(SC[6], 'baton-thermostat-baisse', 60, 650, 480, L[7]+0.3, rot=-2)
tag(SC[6], 70, 1130, 'Pièces peu utilisées', W("utilisées", L[7], 0), '', 38)
tag(SC[6], 70, 1210, 'Chauffe où tu vis', W("vis", L[7], 0), 'acc', 38)

cam(L[8], SC[7])
headline(SC[7], 280, ['Bouche les', "[courants d'air]"], L[8]+0.1, kicker='Geste 3', hl_t=W("courants", L[8], 0), size=100)
sticker(SC[7], 'baton-courants-air', 60, 650, 460, L[8]+0.3, rot=-2)
tag(SC[7], 70, 1130, 'Joints, rideaux épais', W("rideaux", L[8], 0), '', 36)
tag(SC[7], 70, 1210, 'Volets fermés la nuit', W("volets", L[8], 0), 'acc', 36)

cam(L[9], SC[8])
headline(SC[8], 280, ['[Programme]', 'ton chauffage'], L[9]+0.1, kicker='Geste 4', hl_t=W("programme", L[9], 0), size=104)
sticker(SC[8], 'baton-thermostat-baisse', 60, 650, 460, L[9]+0.3, rot=-2)
tag(SC[8], 70, 1130, 'Pas sans besoin', W("besoin", L[9], 0), 'acc', 40)

cam(L[10], SC[9])
headline(SC[9], 280, ['Les [aides]'], L[10]+0.1, kicker='Geste 5', hl_t=W("aides", L[10], 0), size=124)
sticker(SC[9], 'baton-aide-guichet', 60, 650, 520, L[10]+0.3, rot=-2)
tag(SC[9], 70, 1130, 'Chèque énergie, mairie', W("mairie", L[10], 0), '', 36)
tag(SC[9], 70, 1210, 'Associations', W("associations", L[10], 0), 'acc', 40)

cam(L[11], SC[10])
headline(SC[10], 280, ['Du mal à', '[payer] ?'], L[11]+0.1, kicker='Agis vite', hl_t=W("payer", L[11], 0), size=112)
sticker(SC[10], 'baton-mains-tendues', 60, 650, 420, L[11]+0.3, rot=-2)
tag(SC[10], 70, 1130, 'Appelle ton fournisseur', W("fournisseur", L[11], 0), '', 38)
tag(SC[10], 70, 1210, "Avant l'impayé", W("impayé", L[11], 0), 'acc', 40)

cam(L[12], SC[11])
headline(SC[11], 280, ['Pas une', '[honte]'], L[12]+0.1, kicker="Demander de l'aide", hl_t=W("honte", L[12], 0), size=120)
sticker(SC[11], 'baton-serein', 60, 650, 400, L[12]+0.3, rot=-2)
tag(SC[11], 70, 1130, "C'est de la sagesse", W("sagesse", L[12], 0), 'acc', 40)

cam(L[13], SC[12])
headline(SC[12], 300, ['Quel [geste]', 'vas-tu essayer ?'], L[13]+0.1, kicker='À ton tour', hl_t=W("geste", L[13], 0), size=100)
cta = put(SC[12], 70, 760, CTA, "cta")
blur_in(cta, W("commentaire", L[13]) - 0.4, 14)
sfx("click", W("commentaire", L[13]) - 0.4, 0.8)
tag(SC[12], 70, 900, "Abonne-toi", W("abonne", L[13]), "acc", 48)
sticker(SC[12], "baton-pense", 700, 880, 210, L[13]+0.4, rot=3)

cam(L[15], SC[0])
bigword('Maison bien tenue', W("mieux", L[15]), 1.0, y=1260, size=120)
hit(W("mieux", L[15]), 0.9)

build(
    chapters=[('01', 'Facture', 0, 16.4), ('02', 'Verset', 16.4, 29.7), ('03', 'Gestes', 29.7, 58.5), ('04', 'Action', 58.5, 68.09)],
    suppress=[(L[3], L[4]-0.1), (W("mieux", L[15]), DUR)],
)
