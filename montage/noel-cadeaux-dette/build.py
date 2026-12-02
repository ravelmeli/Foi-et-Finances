"""Short « Faut-il s'endetter pour offrir des cadeaux à Noël ? » (Luc 14.28) — style 02, 9:16, ~76 s.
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

THEME = {"brand": "Foi et Finances", "title": "Foi et Finances - Faut-il s'endetter pour offrir des cadeaux à Noël ?", "lang": "fr"}
COLS, ROWS = 3, 15
s.setup(here=HERE, duration=76.2, cols=COLS, rows=ROWS, theme=THEME)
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
sticker(S1, "baton-cadeaux-pile", 20, 650, 620, 0.0, rot=-2, instant=True)
headline(S1, 300, ["Cadeaux", "[sans dette] ?"], 0.0, kicker="Noël approche", hl_t=W("endetter", 0.0), size=104)
bigword("Une règle simple", 4.8, 1.0, y=1260, size=96)
hit(5.2, 0.9)

# --- S2 · la pression de décembre
cam(8.6, S2)
headline(S2, 280, ["La [pression]", "de décembre"], 8.7, kicker="Chaque année", hl_t=W("pression", 8.6), size=100)
sticker(S2, "carte-paiement-fractionne", 40, 650, 560, 8.9, rot=-2)
tag(S2, 70, 1200, "Les vitrines, les promotions", W("promotions", 8.6), "", 34)
tag(S2, 70, 1280, "Le paiement en plusieurs fois", W("plusieurs", 8.6), "", 34)
tag(S2, 70, 1360, "Une dette de fêtes en janvier", W("dette", 12.0), "acc", 34)

# --- S3 · le verset (Luc 14.28)
cam(18.8, S3)
headline(S3, 280, ["Jésus parle", "de [calculer]"], 18.9, kicker="Évangile de Luc", hl_t=W("calculer", 22.8), size=100)
verse = "«&nbsp;Car, lequel de vous, s'il veut bâtir une tour, ne s'assied d'abord pour " + m(0, "calculer la dépense") + " et voir s'il " + m(1, "a de quoi la terminer") + " ?&nbsp;»"
verse_block(S3, "Luc 14.28", W("Luc", 18.8), verse, 22.9, [W("calculer", 22.8), W("terminer", 22.8)], size=50, ref_label="LUC 14.28")
sticker(S3, "livre-croix-ouvert", 60, 1090, 320, 19.4, rot=-3)
sticker(S3, "croix-verte", 600, 1100, 190, 27.0, rot=4)

# --- S4 · calculer, c'est sage
cam(29.1, S4)
headline(S4, 280, ["Calculer,", "c'est [sage]"], 29.2, kicker="Avant de s'engager", hl_t=W("sagesse", 29.1), size=110)
sticker(S4, "baton-plan-tour", 40, 650, 540, 29.3, rot=-2)
tag(S4, 70, 1220, "Pas de l'avarice", W("avarice", 29.1), "acc", 40)

# --- S5 · la règle en quatre gestes
cam(33.3, S5)
headline(S5, 280, ["Quatre", "[gestes]"], 33.4, kicker="La règle", hl_t=W("gestes", 33.3), size=120)
counter(S5, 70, 640, 0, 4, 33.6, 1.0, " gestes", 140)
sticker(S5, "enveloppe-noel", 400, 880, 560, 33.8, rot=3)

# --- S6 · geste 1
cam(36.2, S6)
headline(S6, 280, ["Un [budget]", "total"], 36.3, kicker="Geste 1", hl_t=W("budget", 36.2), size=110)
sticker(S6, "enveloppe-noel", 40, 650, 640, 36.5, rot=-2)
tag(S6, 70, 1130, "Cadeaux, repas, déplacements", W("repas", 36.2), "", 34)
tag(S6, 70, 1210, "Écris-le", W("Écris", 36.2), "acc", 44)

# --- S7 · geste 2
cam(40.6, S7)
headline(S7, 280, ["Une somme par", "[personne]"], 40.7, kicker="Geste 2", hl_t=W("personnes", 40.6), size=96)
sticker(S7, "baton-ecrit-liste", 40, 650, 400, 40.9, rot=-2)
tag(S7, 70, 1130, "Somme atteinte : on s'arrête", W("arrête", 40.6), "acc", 36)

# --- S8 · geste 3
cam(46.9, S8)
headline(S8, 280, ["Ce qui [compte]", "d'abord"], 47.0, kicker="Geste 3", hl_t=W("compte", 46.9), size=100)
sticker(S8, "cadeau-fait-main", 40, 650, 620, 47.1, rot=-2)
tag(S8, 70, 1250, "Un cadeau fait main", W("main", 46.9), "", 36)
tag(S8, 70, 1330, "Un moment partagé", W("moment", 46.9), "", 36)
tag(S8, 70, 1410, "Une lettre sincère", W("lettre", 46.9), "acc", 36)

# --- S9 · geste 4
cam(53.8, S9)
headline(S9, 280, ["Rien que tu", "ne peux [payer]"], 53.9, kicker="Geste 4", hl_t=W("comptant", 53.8), size=92)
sticker(S9, "carte-paiement-fractionne", 40, 650, 560, 54.0, rot=-2)
tag(S9, 70, 1200, "Fractionner : c'est trop", W("fractionner", 53.8), "acc", 38)

# --- S10 · amour contre pression
cam(58.6, S10)
headline(S10, 280, ["Offrir : [amour]", "Dette : pression"], 58.7, kicker="La différence", hl_t=W("amour", 58.6), size=88)
sticker(S10, "famille-table-fete", 40, 650, 640, 58.9, rot=-2)
tag(S10, 70, 1250, "Tes proches retiendront ta présence", W("présence", 58.6), "acc", 32)

# --- S11 · budget serré
cam(65.7, S11)
headline(S11, 280, ["Budget serré ?", "Dis-le [doucement]"], 65.8, kicker="Cette année", hl_t=W("douceur", 65.7), size=84)
sticker(S11, "baton-serein", 60, 650, 320, 66.0, rot=-2)
tag(S11, 70, 1100, "Beaucoup seront soulagés", W("soulagés", 65.7), "acc", 38)

# --- S12 · question aux spectateurs
cam(70.3, S12)
headline(S12, 300, ["Quel budget", "as-tu [fixé] ?"], 70.4, kicker="À ton tour", hl_t=W("fixé", 70.3), size=100)
sticker(S12, "baton-pense", 700, 880, 210, 70.7, rot=3)
cta = put(S12, 70, 760, CTA, "cta")
blur_in(cta, W("commentaire", 70.3) - 0.4, 14)
sfx("click", W("commentaire", 70.3) - 0.4, 0.8)
tag(S12, 70, 900, "Abonne-toi", W("abonne", 70.3), "acc", 48)

# --- fin en boucle
cam(73.6, S1)
bigword("Sans dette", W("dette", 73.6), 1.0, y=1260, size=120)
hit(W("dette", 73.6), 0.9)

# ================================================================ assemble
build(
    chapters=[("01", "Pression", 0, 18.8), ("02", "Verset", 18.8, 33.3), ("03", "Règle", 33.3, 70.3), ("04", "Action", 70.3, DUR)],
    suppress=[(22.8, 29.0)],
)
