"""Short « Dieu peut-il restaurer une situation financière détruite ? » (Joël 2.25) — style 02, 9:16, ~82 s.
Lot 5 de 4 Shorts (banque).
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

THEME = {"brand": "Foi et Finances", "title": "Foi et Finances - Dieu peut-il restaurer une situation financière détruite ?", "lang": "fr"}
COLS, ROWS = 3, 15
s.setup(here=HERE, duration=82.6, cols=COLS, rows=ROWS, theme=THEME)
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
sticker(S1, "baton-ruines-finances", 20, 650, 640, 0.0, rot=-2, instant=True)
headline(S1, 300, ["Finances", "[détruites] ?"], 0.0, kicker="Dieu peut-il restaurer", hl_t=W("détruites", 0.0), size=104)
bigword("Reste jusqu'au bout", 5.2, 1.0, y=1260, size=84)
hit(5.6, 0.9)

# --- S2 · le verset (Joël 2.25)
cam(9.8, S2)
headline(S2, 280, ["Les années", "[dévorées]"], 9.9, kicker="Livre de Joël", hl_t=W("dévorées", 14.0), size=104)
verse = "«&nbsp;Je vous rendrai les années qu'ont " + m(0, "dévorées la sauterelle") + ", le jélek, le hasil et le gazam.&nbsp;»"
verse_block(S2, "Joël 2.25", W("Joël", 9.8), verse, 14.2, [W("dévorées", 14.0)], size=54, ref_label="JOËL 2.25")
sticker(S2, "livre-croix-ouvert", 60, 1090, 320, 10.4, rot=-3)
sticker(S2, "croix-verte", 600, 1100, 190, 19.0, rot=4)

# --- S3 · récoltes détruites, promesse de rétablir
cam(19.6, S3)
headline(S3, 280, ["Rétablir ce qui", "a été [dévoré]"], 19.7, kicker="Un peuple ravagé", hl_t=W("rétablir", 19.6), size=92)
sticker(S3, "champ-sauterelles", 40, 650, 620, 19.9, rot=-2)
tag(S3, 70, 1250, "Récoltes détruites", W("récoltes", 19.6), "", 40)
tag(S3, 70, 1330, "Il promet de rétablir", W("rétablir", 19.6), "acc", 40)

# --- S4 · soyons honnêtes
cam(25.7, S4)
headline(S4, 280, ["Soyons", "[honnêtes]"], 25.8, kicker="Ce que le verset ne dit pas", hl_t=W("honnêtes", 25.7), size=116)
sticker(S4, "baton-serein", 60, 650, 320, 26.0, rot=-2)
tag(S4, 70, 1100, "Pas la même somme", W("somme", 25.7), "", 40)
tag(S4, 70, 1180, "Pas au même moment", W("moment", 25.7), "acc", 40)

# --- S5 · ce que Dieu restaure d'abord
cam(31.0, S5)
headline(S5, 280, ["Il restaure", "d'abord l'[essentiel]"], 31.1, kicker="Ce qui compte le plus", hl_t=W("compte", 31.0), size=92)
sticker(S5, "champ-renaissant", 40, 650, 620, 31.3, rot=-2)
tag(S5, 70, 1250, "L'espérance, la paix", W("espérance", 31.0), "", 38)
tag(S5, 70, 1330, "La sagesse, des relations", W("sagesse", 31.0), "", 38)
tag(S5, 70, 1410, "Un nouveau départ", W("départ", 31.0), "acc", 38)

# --- S6 · cinq étapes
cam(38.6, S6)
headline(S6, 280, ["Cinq", "[étapes]"], 38.7, kicker="Pour reconstruire", hl_t=W("étapes", 38.6), size=120)
counter(S6, 70, 640, 0, 5, 38.9, 1.0, " étapes", 140)
sticker(S6, "liste-cinq-etapes", 480, 880, 480, 39.1, rot=3)

# --- S7 · étape 1
cam(41.5, S7)
headline(S7, 280, ["Regarde en", "[face]"], 41.6, kicker="Étape 1", hl_t=W("face", 41.5), size=116)
sticker(S7, "baton-liste-situation", 40, 650, 520, 41.8, rot=-2)
tag(S7, 70, 1210, "Ce que tu dois", W("dois", 41.5), "", 38)
tag(S7, 70, 1290, "Ce que tu gagnes", W("gagnes", 41.5), "", 38)
tag(S7, 70, 1370, "Ce que tu dépenses", W("dépenses", 41.5), "acc", 38)

# --- S8 · étape 2
cam(47.2, S8)
headline(S8, 280, ["Arrête", "l'[hémorragie]"], 47.3, kicker="Étape 2", hl_t=W("hémorragie", 47.2), size=100)
sticker(S8, "seau-perce", 60, 650, 500, 47.5, rot=-2)
tag(S8, 70, 1230, "Plus de nouvelle dette", W("endetter", 47.2), "acc", 40)

# --- S9 · étape 3
cam(51.4, S9)
headline(S9, 280, ["Sans te", "[détruire]"], 51.5, kicker="Étape 3", hl_t=W("détruire", 51.4), size=116)
sticker(S9, "baton-priere", 60, 650, 320, 51.7, rot=-2)
tag(S9, 70, 1100, "Reconnais tes erreurs", W("reconnais", 51.4), "", 38)
tag(S9, 70, 1180, "Demande pardon", W("pardon", 51.4), "acc", 40)

# --- S10 · étape 4
cam(56.8, S10)
headline(S10, 280, ["Demande de", "l'[aide]"], 56.9, kicker="Étape 4", hl_t=W("aide", 56.8), size=116)
sticker(S10, "main-releve-baton", 40, 650, 560, 57.1, rot=-2)
tag(S10, 70, 1280, "Un conseiller en budget", W("conseiller", 56.8), "", 36)
tag(S10, 70, 1360, "Une personne de confiance", W("confiance", 56.8), "", 36)
tag(S10, 70, 1440, "Ton église", W("église", 56.8), "acc", 40)

# --- S11 · étape 5
cam(62.0, S11)
headline(S11, 280, ["Petits", "[pas]"], 62.1, kicker="Étape 5", hl_t=W("petits", 62.0), size=130)
sticker(S11, "mur-reconstruit-briques", 40, 650, 620, 62.3, rot=-2)
tag(S11, 70, 1280, "Un premier palier", W("palier", 62.0), "", 40)
tag(S11, 70, 1360, "Puis un autre", W("autre", 62.0), "acc", 40)

# --- S12 · l'essentiel
cam(67.1, S12)
headline(S12, 280, ["Toujours", "[restauré]"], 67.2, kicker="Ce que Dieu fait", hl_t=W("restaure", 67.1), size=116)
sticker(S12, "champ-renaissant", 40, 650, 560, 67.4, rot=-2)
tag(S12, 70, 1230, "Ton espérance, ta dignité", W("dignité", 67.1), "acc", 38)
tag(S12, 70, 1310, "Pas promis : montant ni date", W("promet", 71.2), "", 36)

# --- S13 · question aux spectateurs
cam(74.7, S13)
headline(S13, 300, ["Quelle première", "[étape] ?"], 74.8, kicker="Cette semaine", hl_t=W("étape", 74.7, 0), size=104)
sticker(S13, "baton-pense", 700, 880, 210, 75.1, rot=3)
cta = put(S13, 70, 760, CTA, "cta")
blur_in(cta, W("commentaire", 74.7) - 0.4, 14)
sfx("click", W("commentaire", 74.7) - 0.4, 0.8)
tag(S13, 70, 900, "Abonne-toi", W("abonne", 74.7), "acc", 48)

# --- fin en boucle
cam(79.5, S1)
bigword("Ne désespère pas", W("désespère", 79.5), 1.0, y=1260, size=92)
hit(W("désespère", 79.5), 0.9)

# ================================================================ assemble
build(
    chapters=[("01", "Verset", 0, 19.6), ("02", "Honnêteté", 19.6, 38.6), ("03", "Étapes", 38.6, 74.7), ("04", "Action", 74.7, DUR)],
    suppress=[(14.2, 19.4)],
)
