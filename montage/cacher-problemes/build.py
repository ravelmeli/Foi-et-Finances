"""Short « Pourquoi cacher ses problèmes financiers les aggrave » (Proverbes 28.13) — style 02, 9:16.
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

THEME = {"brand": "Foi et Finances", "title": "Foi et Finances - Pourquoi cacher ses problèmes financiers les aggrave", "lang": "fr"}
COLS, ROWS = 3, 15
s.setup(here=HERE, duration=86.05, cols=COLS, rows=ROWS, theme=THEME)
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



L = [0.0, 7.9, 12.7, 19.1, 23.9, 31.5, 37.2, 40.5, 45.9, 50.7, 54.4, 58.6, 63.3, 75.4, 78.7, 82.7]

cam(L[0], SC[0])
sticker(SC[0], 'baton-cache-courriers', 20, 650, 640, 0.0, rot=-2, instant=True)
headline(SC[0], 280, ['Cacher un', '[problème] ?'], L[0]+0.1, kicker="Sur l'argent", hl_t=W("problème", 0.0, 0), size=112)
bigword('Une première étape', L[1]+1.0, 1.0, y=1260, size=88)
hit(L[1]+1.0+0.4, 0.9)

cam(L[2], SC[1])
headline(SC[1], 280, ['La [honte]', 'fait taire'], L[2]+0.1, kicker='On se tait', hl_t=W("honte", L[2], 0), size=116)
sticker(SC[1], 'baton-seul-honte', 60, 650, 400, L[2]+0.3, rot=-2)
tag(SC[1], 70, 1130, 'On évite les courriers', W("courriers", L[2], 0), '', 38)
tag(SC[1], 70, 1210, "Ça s'aggrave en silence", W("silence", L[2], 0), 'acc', 38)

cam(L[3], SC[2])
headline(SC[2], 280, ['Sortir', "de [l'ombre]"], L[3]+0.1, kicker='Livre des Proverbes', hl_t=W("Proverbes", L[3], 0), size=108)
verse = "«&nbsp;Celui qui " + m(0, "cache ses transgressions") + " ne prospérera point, mais celui qui les avoue et les délaisse " + m(1, "obtiendra miséricorde") + ".&nbsp;»"
verse_block(SC[2], 'Proverbes 28.13', W("Proverbes", L[3]), verse, L[4], [W("cache", L[4], 0), W("miséricorde", L[4], 0)], size=48, ref_label='PROVERBES 28.13')
sticker(SC[2], "livre-croix-ouvert", 60, 1090, 320, L[3]+0.7, rot=-3)
sticker(SC[2], "croix-verte", 600, 1100, 190, L[4]+3.0, rot=4)

cam(L[5], SC[3])
headline(SC[3], 280, ['Sortir de', "[l'ombre]"], L[5]+0.1, kicker='Pas se punir', hl_t=W("ombre", L[5], 0), size=112)
sticker(SC[3], 'baton-soulage-lumiere', 60, 650, 440, L[5]+0.3, rot=-2)
tag(SC[3], 70, 1150, 'Pas tout dire à tout le monde', W("monde", L[5], 0), 'acc', 32)

cam(L[6], SC[4])
headline(SC[4], 280, ['Cinq [raisons]'], L[6]+0.1, kicker='Cacher aggrave tout', hl_t=W("raisons", L[6], 0), size=118)
counter(SC[4], 70, 640, 0, 5, L[6]+0.3, 1.0, ' raisons', 140)
sticker(SC[4], 'liste-cinq-etapes', 480, 880, 480, L[6]+0.3, rot=-2)

cam(L[7], SC[5])
headline(SC[5], 280, ['Le problème', '[grandit]'], L[7]+0.1, kicker='Raison 1', hl_t=W("grandit", L[7], 0), size=112)
sticker(SC[5], 'boule-neige-dette-cachee', 30, 650, 560, L[7]+0.3, rot=-2)
tag(SC[5], 70, 1150, 'Retards, frais, intérêts', W("intérêts", L[7], 0), 'acc', 38)

cam(L[8], SC[6])
headline(SC[6], 280, ['La honte', '[isole]'], L[8]+0.1, kicker='Raison 2', hl_t=W("isole", L[8], 0), size=118)
sticker(SC[6], 'baton-seul-honte', 60, 650, 400, L[8]+0.3, rot=-2)
tag(SC[6], 70, 1130, 'Plus léger à plusieurs', W("plusieurs", L[8], 0), 'acc', 38)

cam(L[9], SC[7])
headline(SC[7], 280, ['Décisions', 'de [peur]'], L[9]+0.1, kicker='Raison 3', hl_t=W("peur", L[9], 0), size=118)
sticker(SC[7], 'baton-decide-peur', 40, 650, 540, L[9]+0.3, rot=-2)
tag(SC[7], 70, 1150, "Dans l'urgence", W("urgence", L[9], 0), 'acc', 42)

cam(L[10], SC[8])
headline(SC[8], 280, ['Aucune', '[aide]'], L[10]+0.1, kicker='Raison 4', hl_t=W("aide", L[10], 0), size=130)
sticker(SC[8], 'baton-cache-courriers', 60, 650, 460, L[10]+0.3, rot=-2)
tag(SC[8], 70, 1130, 'Personne ne sait', W("sait", L[10], 0), 'acc', 42)

cam(L[11], SC[9])
headline(SC[9], 280, ['Tes proches', "à [l'écart]"], L[11]+0.1, kicker='Raison 5', hl_t=W("écart", L[11], 0), size=108)
sticker(SC[9], 'baton-tiraille', 60, 650, 340, L[11]+0.3, rot=-2)
tag(SC[9], 70, 1130, "Ils l'apprendront plus durement", W("durement", L[11], 0), 'acc', 32)

cam(L[12], SC[10])
headline(SC[10], 280, ['Une personne', 'de [confiance]'], L[12]+0.1, kicker='Première étape', hl_t=W("confiance", L[12], 0), size=100)
sticker(SC[10], 'baton-parle-confiance', 40, 650, 520, L[12]+0.3, rot=-2)
tag(SC[10], 70, 1150, 'Conjoint, ami mûr, église', W("église", L[12], 0), '', 36)
tag(SC[10], 70, 1230, 'Ou un conseiller en budget', W("conseiller", L[12], 0), 'acc', 34)

cam(W("simplement", L[12]), SC[11])
headline(SC[11], 280, ["« J'ai besoin", "d'[aide] »"], W("simplement", L[12])+0.1, kicker='Dis simplement', hl_t=W("aide", W("simplement", L[12]), 0), size=100)
sticker(SC[11], 'baton-soulage-lumiere', 60, 650, 380, W("simplement", L[12])+0.3, rot=-2)
tag(SC[11], 70, 1230, "Ce n'est pas un échec", W("échec", L[13], 0), 'acc', 38)

cam(L[14], SC[12])
headline(SC[12], 300, ['À qui en', '[parler] ?'], L[14]+0.1, kicker='À ton tour', hl_t=W("parler", L[14], 0), size=108)
cta = put(SC[12], 70, 760, CTA, "cta")
blur_in(cta, W("commentaire", L[14]) - 0.4, 14)
sfx("click", W("commentaire", L[14]) - 0.4, 0.8)
tag(SC[12], 70, 900, "Abonne-toi", W("abonne", L[14]), "acc", 48)
sticker(SC[12], "baton-pense", 700, 880, 210, L[14]+0.4, rot=3)

cam(L[15], SC[0])
bigword('Une dette dite', W("dite", L[15]), 1.0, y=1260, size=120)
hit(W("dite", L[15]), 0.9)

build(
    chapters=[('01', 'Silence', 0, 19.1), ('02', 'Verset', 19.1, 37.2), ('03', 'Raisons', 37.2, 78.7), ('04', 'Action', 78.7, 88)],
    suppress=[(L[4], L[5]-0.1), (W("dite", L[15]), DUR)],
)
