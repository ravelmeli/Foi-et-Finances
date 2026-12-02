"""Short « Résolutions financières : pourquoi elles tombent en janvier » (Luc 16.10) — style 02, 9:16, ~72 s.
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

THEME = {"brand": "Foi et Finances", "title": "Foi et Finances - Résolutions financières : pourquoi elles tombent en janvier (et comment les tenir)", "lang": "fr"}
COLS, ROWS = 3, 15
s.setup(here=HERE, duration=72.2, cols=COLS, rows=ROWS, theme=THEME)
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
sticker(S1, "calendrier-nouvelle-annee", 40, 650, 560, 0.0, rot=-2, instant=True)
headline(S1, 300, ["Résolutions", "[financières]"], 0.0, kicker="Chaque janvier", hl_t=W("résolutions", 0.0) if False else 0.9, size=100)
bigword("Comment les tenir", 5.4, 1.0, y=1260, size=96)
hit(5.8, 0.9)

# --- S2 · le problème : la taille de la promesse
cam(8.5, S2)
headline(S2, 280, ["Le problème :", "la [taille]"], 8.6, kicker="Pas la volonté", hl_t=W("taille", 8.5), size=100)
sticker(S2, "baton-nuage-inquiet", 60, 650, 300, 8.8, rot=-2)
tag(S2, 70, 1100, "Beaucoup de résolutions", W("beaucoup", 8.5), "", 38)
tag(S2, 70, 1180, "Peu tenues jusqu'au bout", W("peu", 8.5), "acc", 38)

# --- S3 · le verset (Luc 16.10)
cam(17.2, S3)
headline(S3, 280, ["Fidèle dans", "le [petit]"], 17.3, kicker="Évangile de Luc", hl_t=W("moindres", 21.2), size=104)
verse = "«&nbsp;Celui qui est " + m(0, "fidèle dans les moindres choses") + " l'est aussi " + m(1, "dans les grandes") + ".&nbsp;»"
verse_block(S3, "Luc 16.10", W("Luc", 17.2), verse, 21.3, [W("fidèle", 21.2), W("grandes", 21.2)], size=58, ref_label="LUC 16.10")
sticker(S3, "livre-croix-ouvert", 60, 1090, 320, 17.8, rot=-3)
sticker(S3, "croix-verte", 600, 1100, 190, 24.0, rot=4)

# --- S4 · le petit d'abord
cam(24.9, S4)
headline(S4, 280, ["Le [petit]", "d'abord"], 25.0, kicker="La fidélité commence là", hl_t=W("petit", 24.9), size=110)
sticker(S4, "escalier-trois-marches", 40, 650, 540, 25.1, rot=-2)
tag(S4, 70, 1230, "Pas la grande révolution", W("révolution", 24.9), "acc", 38)

# --- S5 · la méthode
cam(28.7, S5)
headline(S5, 280, ["Cinq", "[clés]"], 28.8, kicker="Voici comment", hl_t=W("comment", 28.7), size=120)
counter(S5, 70, 640, 0, 5, 29.0, 1.0, " clés", 140)
sticker(S5, "baton-une-resolution", 480, 880, 400, 29.2, rot=3)

# --- S6 · clé 1
cam(30.6, S6)
headline(S6, 280, ["Une seule", "[résolution]"], 30.7, kicker="Clé 1", hl_t=W("seule", 30.6), size=104)
sticker(S6, "baton-une-resolution", 40, 650, 480, 30.8, rot=-2)
tag(S6, 70, 1200, "Pas dix", W("10", 30.6), "", 44)
tag(S6, 70, 1280, "Noter chaque dépense", W("noter", 30.6), "", 36)
tag(S6, 70, 1360, "Ou mettre un peu de côté", W("côté", 30.6), "acc", 36)

# --- S7 · clé 2
cam(37.7, S7)
headline(S7, 280, ["Rends-la", "[mesurable]"], 37.8, kicker="Clé 2", hl_t=W("mesurable", 37.7), size=104)
sticker(S7, "baton-ecrit-liste", 60, 650, 360, 37.9, rot=-2)
tag(S7, 70, 1150, "Pas : je dépenserai moins", W("dépenserai", 37.7), "", 34)
tag(S7, 70, 1230, "Mais : dix euros chaque vendredi", W("vendredi", 37.7), "acc", 32)

# --- S8 · clé 3
cam(43.8, S8)
headline(S8, 280, ["[Automatise]"], 43.9, kicker="Clé 3", hl_t=W("automatise", 43.8), size=120)
sticker(S8, "tirelire-virement-auto", 40, 650, 480, 44.0, rot=-2)
tag(S8, 70, 1290, "Un virement programmé", W("virement", 43.8), "acc", 38)

# --- S9 · clé 4
cam(47.8, S9)
headline(S9, 280, ["Un [rendez-vous]", "fixe"], 47.9, kicker="Clé 4", hl_t=W("rendez", 47.8), size=96)
sticker(S9, "baton-rdv-comptes", 40, 650, 540, 48.0, rot=-2)
tag(S9, 70, 1230, "Dix minutes chaque dimanche", W("dimanche", 47.8), "acc", 36)

# --- S10 · clé 5
cam(52.0, S10)
headline(S10, 280, ["Raté ?", "[Reprends]"], 52.1, kicker="Clé 5", hl_t=W("reprends", 52.0), size=110)
sticker(S10, "baton-releve-grace", 40, 650, 560, 52.2, rot=-2)
tag(S10, 70, 1250, "Ne te condamne pas", W("condamne", 52.0), "", 38)
tag(S10, 70, 1330, "La grâce vaut pour ton budget", W("grâce", 52.0), "acc", 34)

# --- S11 · partage
cam(57.0, S11)
headline(S11, 280, ["Partage ta", "[résolution]"], 57.1, kicker="Une personne de confiance", hl_t=W("confiance", 57.0), size=100)
sticker(S11, "baton-partage-confiance", 40, 650, 600, 57.2, rot=-2)
tag(S11, 70, 1240, "Cela aide à tenir", W("tenir", 57.0), "acc", 40)

# --- S12 · un petit pas tenu
cam(61.0, S12)
headline(S12, 280, ["Un petit pas", "[tenu]"], 61.1, kicker="Aucune garantie, mais", hl_t=W("petit", 61.0), size=104)
sticker(S12, "escalier-trois-marches", 40, 650, 520, 61.2, rot=-2)
tag(S12, 70, 1220, "Vaut mieux qu'un grand projet oublié", W("oublié", 61.0), "acc", 30)

# --- S13 · question aux spectateurs
cam(65.9, S13)
headline(S13, 300, ["Quelle est ta", "[résolution] ?"], 66.0, kicker="À ton tour", hl_t=W("résolution", 65.9), size=96)
sticker(S13, "baton-pense", 700, 880, 210, 66.3, rot=3)
cta = put(S13, 70, 760, CTA, "cta")
blur_in(cta, W("commentaire", 65.9) - 0.4, 14)
sfx("click", W("commentaire", 65.9) - 0.4, 0.8)
tag(S13, 70, 900, "Abonne-toi", W("abonne", 65.9), "acc", 48)

# --- fin en boucle
cam(69.2, S1)
bigword("Commence petit", W("commence", 69.2), 1.0, y=1260, size=110)
hit(W("commence", 69.2), 0.9)

# ================================================================ assemble
build(
    chapters=[("01", "Problème", 0, 17.2), ("02", "Verset", 17.2, 28.7), ("03", "Clés", 28.7, 65.9), ("04", "Action", 65.9, DUR)],
    suppress=[(21.2, 24.8)],
)
