"""Short « Donner en fin d'année : par émotion ou avec un plan ? » (2 Corinthiens 9.7) — style 02, 9:16, ~72 s.
Lot 6 de 4 Shorts d'actualité. Acquis : mots géants, compteurs, séquence « verset » identique, boucle ouverte refermée, fin qui revient sur la première image.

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

THEME = {"brand": "Foi et Finances", "title": "Foi et Finances - Donner en fin d'année : par émotion ou avec un plan ?", "lang": "fr"}
COLS, ROWS = 3, 15
s.setup(here=HERE, duration=71.6, cols=COLS, rows=ROWS, theme=THEME)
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
sticker(S1, "baton-appels-nombreux", 20, 650, 640, 0.0, rot=-2, instant=True)
headline(S1, 300, ["Donner en", "[décembre]"], 0.0, kicker="Les appels se multiplient", hl_t=W("décembre", 0.0), size=110)
bigword("Trois étapes", 6.2, 1.0, y=1260, size=100)
hit(6.6, 0.9)

# --- S2 · le risque : l'émotion
cam(9.2, S2)
headline(S2, 280, ["Le risque :", "[l'émotion]"], 9.3, kicker="Tout touche le cœur", hl_t=W("émotion", 9.2), size=104)
sticker(S2, "baton-nuage-inquiet", 60, 650, 300, 9.5, rot=-2)
tag(S2, 70, 1100, "Associations, églises, collectes", W("collectes", 9.2), "", 34)
tag(S2, 70, 1180, "Réseaux sociaux", W("réseaux", 9.2), "", 38)
tag(S2, 70, 1260, "Donner puis regretter", W("regretter", 9.2), "", 36)
tag(S2, 70, 1340, "Ou ne plus rien donner", W("plus", 14.0), "acc", 36)

# --- S3 · le verset (2 Corinthiens 9.7)
cam(21.1, S3)
headline(S3, 280, ["Donner avec", "[joie]"], 21.2, kicker="Deuxième lettre aux Corinthiens", hl_t=W("joie", 24.9), size=110)
verse = "«&nbsp;Que chacun donne " + m(0, "comme il l'a résolu en son cœur") + ", sans tristesse ni contrainte ; car Dieu aime " + m(1, "celui qui donne avec joie") + ".&nbsp;»"
verse_block(S3, "2 Corinthiens 9.7", W("Corinthiens", 21.1), verse, 24.9, [W("résolu", 24.8), W("joie", 28.0)], size=50, ref_label="2 CORINTHIENS 9.7")
sticker(S3, "livre-croix-ouvert", 60, 1090, 320, 21.7, rot=-3)
sticker(S3, "croix-verte", 600, 1100, 190, 31.0, rot=4)

# --- S4 · un don décidé d'avance
cam(31.6, S4)
headline(S4, 280, ["Un don", "[décidé] d'avance"], 31.7, kicker="Résolu en son cœur", hl_t=W("réfléchi", 31.6), size=96)
sticker(S4, "baton-choisit-causes", 60, 650, 340, 31.9, rot=-2)
tag(S4, 70, 1130, "Un don réfléchi", W("réfléchi", 31.6), "acc", 40)

# --- S5 · la méthode
cam(36.5, S5)
headline(S5, 280, ["Trois", "[étapes]"], 36.6, kicker="La méthode", hl_t=W("méthode", 36.5), size=120)
counter(S5, 70, 640, 0, 3, 36.8, 0.9, " étapes", 140)
sticker(S5, "enveloppe-dons-coeur", 480, 880, 460, 37.0, rot=3)

# --- S6 · étape 1
cam(38.4, S6)
headline(S6, 280, ["Une [enveloppe]", "de dons"], 38.5, kicker="Étape 1", hl_t=W("enveloppe", 38.4), size=100)
sticker(S6, "enveloppe-dons-coeur", 40, 650, 620, 38.6, rot=-2)
tag(S6, 70, 1130, "Selon ta situation, même modeste", W("modeste", 38.4), "", 32)
tag(S6, 70, 1210, "Elle fait partie de ton budget", W("budget", 38.4), "acc", 34)

# --- S7 · étape 2
cam(44.6, S7)
headline(S7, 280, ["Choisis tes", "[causes]"], 44.7, kicker="Étape 2", hl_t=W("causes", 44.6), size=110)
sticker(S7, "baton-choisit-causes", 60, 650, 340, 44.9, rot=-2)
tag(S7, 70, 1130, "À l'avance", W("avance", 44.6), "", 40)
tag(S7, 70, 1210, "Pas à chaque sollicitation", W("sollicitation", 44.6), "acc", 36)

# --- S8 · étape 3
cam(50.6, S8)
headline(S8, 280, ["Vérifie ceux", "à qui tu [donnes]"], 50.7, kicker="Étape 3", hl_t=W("donnes", 50.6), size=80)
sticker(S8, "loupe-don-transparent", 40, 650, 560, 50.8, rot=-2)
tag(S8, 70, 1230, "Que deviennent les dons ?", W("deviennent", 50.6), "", 34)
tag(S8, 70, 1310, "Des comptes transparents ?", W("transparents", 50.6), "acc", 34)

# --- S9 · enveloppe vide
cam(54.8, S9)
headline(S9, 280, ["Enveloppe vide :", "dire [non]"], 54.9, kicker="Sans culpabilité", hl_t=W("non", 54.8), size=100)
sticker(S9, "baton-repas-partage", 40, 650, 600, 55.0, rot=-2)
tag(S9, 70, 1260, "Du temps, une visite, un repas", W("repas", 54.8), "acc", 34)

# --- S10 · pas une compétition
cam(61.1, S10)
headline(S10, 280, ["Pas une", "[compétition]"], 61.2, kicker="Donner", hl_t=W("compétition", 61.1), size=104)
sticker(S10, "main-don-joyeux", 40, 650, 640, 61.3, rot=-2)
tag(S10, 70, 1160, "Petit don + joie", W("petit", 61.1), "", 40)
tag(S10, 70, 1240, "Gros don + pression", W("gros", 61.1), "acc", 40)

# --- S11 · question aux spectateurs
cam(66.1, S11)
headline(S11, 300, ["À quoi sert", "ton [enveloppe] ?"], 66.2, kicker="À ton tour", hl_t=W("enveloppe", 66.1), size=100)
sticker(S11, "baton-pense", 700, 880, 210, 66.5, rot=3)
cta = put(S11, 70, 760, CTA, "cta")
blur_in(cta, W("commentaire", 66.1) - 0.4, 14)
sfx("click", W("commentaire", 66.1) - 0.4, 0.8)
tag(S11, 70, 900, "Abonne-toi", W("abonne", 66.1), "acc", 48)

# --- fin en boucle
cam(69.8, S1)
bigword("Avec un plan", W("plan", 69.8), 1.0, y=1260, size=110)
hit(W("plan", 69.8), 0.9)

# ================================================================ assemble
build(
    chapters=[("01", "Risque", 0, 21.1), ("02", "Verset", 21.1, 36.5), ("03", "Méthode", 36.5, 66.1), ("04", "Action", 66.1, DUR)],
    suppress=[(24.8, 31.5)],
)
