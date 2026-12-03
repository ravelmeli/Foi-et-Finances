"""Short « Comment dire non aux demandes d'argent » (Matthieu 5.37) — style 02, 9:16, ~80 s.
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

THEME = {"brand": "Foi et Finances", "title": "Foi et Finances - Comment dire non aux demandes d'argent", "lang": "fr"}
COLS, ROWS = 3, 15
s.setup(here=HERE, duration=79.7, cols=COLS, rows=ROWS, theme=THEME)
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
sticker(S1, "baton-mains-tendues", 20, 650, 640, 0.0, rot=-2, instant=True)
headline(S1, 300, ["Dire [non]", "à l'argent"], 0.0, kicker="Sans culpabilité", hl_t=W("non", 0.0, 0), size=112)
bigword("Une phrase simple", 5.2, 1.0, y=1260, size=88)
hit(5.6, 0.9)

# --- S2 · le piège de l'égoïsme
cam(9.4, S2)
headline(S2, 280, ["Dire non =", "[égoïste] ?"], 9.5, kicker="Le piège", hl_t=W("égoïste", 9.4), size=108)
sticker(S2, "baton-tiraille", 60, 650, 320, 9.7, rot=-2)
tag(S2, 70, 1100, "Alors on dit oui", W("oui", 12.0), "", 40)
tag(S2, 70, 1180, "Et le budget le paie", W("budget", 12.0), "acc", 40)

# --- S3 · le verset (Matthieu 5.37)
cam(15.9, S3)
headline(S3, 280, ["Oui, oui,", "[non], non"], 16.0, kicker="Évangile de Matthieu", hl_t=W("oui", 21.4, 2), size=108)
verse = "«&nbsp;Que votre parole soit " + m(0, "oui, oui") + ", " + m(1, "non, non") + ".&nbsp;»"
verse_block(S3, "Matthieu 5.37", W("Matthieu", 15.9), verse, 21.5, [W("oui", 21.4, 0), W("non", 22.5, 0)], size=60, ref_label="MATTHIEU 5.37")
sticker(S3, "livre-croix-ouvert", 60, 1090, 320, 16.6, rot=-3)
sticker(S3, "croix-verte", 600, 1100, 190, 24.0, rot=4)

# --- S4 · sincère
cam(24.7, S4)
headline(S4, 280, ["Un oui", "[sincère]"], 24.8, kicker="Un non aussi", hl_t=W("sincère", 24.7), size=120)
sticker(S4, "baton-serein", 60, 650, 320, 25.0, rot=-2)
tag(S4, 70, 1100, "Sans détour", W("détour", 24.7), "", 40)
tag(S4, 70, 1180, "Sans mensonge", W("mensonge", 24.7), "acc", 40)

# --- S5 · un acte d'amour
cam(29.0, S5)
headline(S5, 280, ["Un non,", "un acte d'[amour]"], 29.1, kicker="Pour ta famille", hl_t=W("amour", 29.0), size=96)
sticker(S5, "famille-sortie", 40, 650, 620, 29.3, rot=-2)
tag(S5, 70, 1250, "Envers ta famille", W("famille", 29.0), "", 40)
tag(S5, 70, 1330, "Et envers toi-même", W("toi-même", 29.0), "acc", 40)

# --- S6 · cinq réflexes
cam(33.8, S6)
headline(S6, 280, ["Cinq", "[réflexes]"], 33.9, kicker="Voici", hl_t=W("réflexes", 33.8), size=120)
counter(S6, 70, 640, 0, 5, 34.1, 1.0, " réflexes", 140)
sticker(S6, "liste-cinq-etapes", 480, 880, 480, 34.3, rot=3)

# --- S7 · réflexe 1
cam(35.9, S7)
headline(S7, 280, ["Prends du", "[temps]"], 36.0, kicker="Réflexe 1", hl_t=W("temps", 35.9), size=120)
sticker(S7, "baton-prend-temps", 60, 650, 400, 36.2, rot=-2)
tag(S7, 70, 1100, "Je te réponds demain", W("demain", 35.9), "acc", 38)
tag(S7, 70, 1180, "Pas sous pression", W("pression", 38.0), "", 40)

# --- S8 · réflexe 2
cam(41.6, S8)
headline(S8, 280, ["Tes [priorités]", "d'abord"], 41.7, kicker="Réflexe 2", hl_t=W("priorités", 41.6), size=104)
sticker(S8, "balance-famille-demande", 40, 650, 620, 41.9, rot=-2)
tag(S8, 70, 1250, "Loyer, courses", W("loyer", 41.6), "", 40)
tag(S8, 70, 1330, "Dettes, famille", W("dettes", 41.6), "acc", 40)

# --- S9 · réflexe 3
cam(47.9, S9)
headline(S9, 280, ["Clair, [doux],", "sans discours"], 48.0, kicker="Réflexe 3", hl_t=W("douceur", 47.9), size=92)
sticker(S9, "baton-non-doux", 60, 650, 340, 48.2, rot=-2)
tag(S9, 70, 1110, "Plus tu t'expliques", W("expliques", 47.9), "", 38)
tag(S9, 70, 1190, "Plus on discute", W("discute", 47.9), "acc", 40)

# --- S10 · réflexe 4
cam(54.1, S10)
headline(S10, 280, ["Aide", "[autrement]"], 54.2, kicker="Réflexe 4", hl_t=W("autre", 54.1), size=116)
sticker(S10, "baton-aide-autrement", 40, 650, 620, 54.4, rot=-2)
tag(S10, 70, 1250, "Un conseil, un repas", W("conseil", 54.1), "", 38)
tag(S10, 70, 1330, "Du temps, une adresse utile", W("adresse", 54.1), "acc", 36)

# --- S11 · réflexe 5
cam(59.0, S11)
headline(S11, 280, ["Ne te", "[culpabilise] pas"], 59.1, kicker="Réflexe 5", hl_t=W("culpabilise", 59.0), size=96)
sticker(S11, "baton-paix-coeur", 60, 650, 340, 59.3, rot=-2)
tag(S11, 70, 1110, "Pas un rejet de la personne", W("rejet", 59.0), "acc", 36)

# --- S12 · la phrase
cam(63.1, S12)
headline(S12, 280, ["La [phrase]", "qui protège"], 63.2, kicker="À retenir", hl_t=W("phrase", 63.1), size=110)
sticker(S12, "baton-serein", 60, 650, 320, 63.4, rot=-2)
tag(S12, 70, 1100, "Je ne peux pas,", W("peux", 63.1), "acc", 52)
tag(S12, 70, 1190, "mais je pense à toi.", W("pense", 63.1), "acc", 52)

# --- S13 · signal d'alerte
cam(67.2, S13)
headline(S13, 280, ["Pression,", "[chantage] ?"], 67.3, kicker="Méfie-toi", hl_t=W("chantage", 67.2), size=110)
sticker(S13, "drapeau-rouge", 60, 650, 380, 67.5, rot=-2)
tag(S13, 70, 1130, "Urgence", W("urgence", 67.2), "", 44)
tag(S13, 70, 1210, "Signal d'alerte", W("alerte", 67.2), "acc", 44)

# --- S14 · question aux spectateurs
cam(72.6, S14)
headline(S14, 300, ["Quelle demande", "est [difficile] ?"], 72.7, kicker="À ton tour", hl_t=W("difficile", 72.6), size=96)
sticker(S14, "baton-pense", 700, 880, 210, 73.0, rot=3)
cta = put(S14, 70, 760, CTA, "cta")
blur_in(cta, W("commentaire", 72.6) - 0.4, 14)
sfx("click", W("commentaire", 72.6) - 0.4, 0.8)
tag(S14, 70, 900, "Abonne-toi", W("abonne", 72.6), "acc", 48)

# --- fin en boucle
cam(76.3, S1)
bigword("Un non doux", W("doux", 76.3), 1.0, y=1260, size=120)
hit(W("doux", 76.3), 0.9)

# ================================================================ assemble
build(
    chapters=[("01", "Piège", 0, 15.9), ("02", "Verset", 15.9, 33.8), ("03", "Réflexes", 33.8, 72.6), ("04", "Action", 72.6, DUR)],
    suppress=[(21.5, 24.6)],
)
