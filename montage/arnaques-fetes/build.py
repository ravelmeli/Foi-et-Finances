"""Short « Arnaques de fin d'année : comment ne pas te faire piéger » (Proverbes 14.15) — style 02, 9:16, ~76 s.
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

THEME = {"brand": "Foi et Finances", "title": "Foi et Finances - Arnaques de fin d'année : comment ne pas te faire piéger", "lang": "fr"}
COLS, ROWS = 3, 15
s.setup(here=HERE, duration=76.0, cols=COLS, rows=ROWS, theme=THEME)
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
sticker(S1, "telephone-faux-concours", 20, 650, 640, 0.0, rot=-2, instant=True)
headline(S1, 300, ["Arnaques de", "[fin d'année]"], 0.0, kicker="En décembre", hl_t=W("arnaques", 0.0), size=100)
bigword("Cinq réflexes", 5.2, 1.0, y=1260, size=100)
hit(5.6, 0.9)

# --- S2 · pourquoi cette période
cam(10.1, S2)
headline(S2, 280, ["Pourquoi", "[décembre] ?"], 10.2, kicker="La bonne période pour eux", hl_t=W("période", 10.1), size=110)
sticker(S2, "baton-pense", 60, 650, 300, 10.4, rot=-2)
tag(S2, 70, 1100, "On achète vite", W("vite", 10.1), "", 40)
tag(S2, 70, 1180, "On cherche les bonnes affaires", W("affaires", 10.1), "", 36)
tag(S2, 70, 1260, "On veut être généreux", W("généreux", 10.1), "acc", 40)

# --- S3 · le verset (Proverbes 14.15)
cam(17.8, S3)
headline(S3, 280, ["Le [prudent]", "est attentif"], 17.9, kicker="Livre des Proverbes", hl_t=W("prudent", 22.2), size=100)
verse = "«&nbsp;L'homme simple " + m(0, "croit tout ce qu'on dit") + ", mais l'homme prudent " + m(1, "est attentif à ses pas") + ".&nbsp;»"
verse_block(S3, "Proverbes 14.15", W("Proverbes", 17.8), verse, 22.3, [W("croit", 22.2), W("attentif", 22.2)], size=54, ref_label="PROVERBES 14.15")
sticker(S3, "livre-croix-ouvert", 60, 1090, 320, 18.4, rot=-3)
sticker(S3, "croix-verte", 600, 1100, 190, 26.0, rot=4)

# --- S4 · prudent n'est pas manquer de foi
cam(26.8, S4)
headline(S4, 280, ["Prudent,", "pas [sans foi]"], 26.9, kicker="Veiller sur ce qui t'est confié", hl_t=W("foi", 26.8), size=104)
sticker(S4, "baton-serein", 60, 650, 320, 27.1, rot=-2)
tag(S4, 70, 1100, "Une vraie sagesse", W("veiller", 26.8), "acc", 38)

# --- S5 · cinq réflexes
cam(30.5, S5)
headline(S5, 280, ["Cinq", "[réflexes]"], 30.6, kicker="Voici", hl_t=W("réflexes", 30.5), size=120)
counter(S5, 70, 640, 0, 5, 30.8, 1.0, " réflexes", 140)
sticker(S5, "bouclier-alerte", 480, 880, 480, 31.0, rot=3)

# --- S6 · réflexe 1
cam(32.7, S6)
headline(S6, 280, ["Trop beau", "pour être [vrai]"], 32.8, kicker="Réflexe 1", hl_t=W("vrai", 32.7), size=100)
sticker(S6, "boutique-trop-belle", 40, 650, 620, 32.9, rot=-2)
bigword("Méfie-toi", W("méfie", 32.7), 0.9, y=1300, size=110)

# --- S7 · réflexe 2
cam(36.2, S7)
headline(S7, 280, ["Vérifie", "le [site]"], 36.3, kicker="Réflexe 2", hl_t=W("site", 36.2), size=110)
sticker(S7, "baton-prudent-loupe", 40, 650, 500, 36.5, rot=-2)
tag(S7, 70, 1200, "L'adresse exacte", W("adresse", 36.2), "", 38)
tag(S7, 70, 1280, "Les mentions légales", W("mentions", 36.2), "", 38)
tag(S7, 70, 1360, "Des avis indépendants", W("avis", 36.2), "acc", 38)

# --- S8 · réflexe 3
cam(41.2, S8)
headline(S8, 280, ["Jamais sous", "l'[urgence]"], 41.3, kicker="Réflexe 3", hl_t=W("urgence", 41.2), size=104)
sticker(S8, "drapeau-rouge", 60, 650, 380, 41.5, rot=-2)
tag(S8, 70, 1130, "Un message qui presse de payer", W("presse", 41.2), "", 34)
tag(S8, 70, 1210, "Signal d'alerte", W("alerte", 41.2), "acc", 44)

# --- S9 · réflexe 4
cam(47.0, S9)
headline(S9, 280, ["Codes bancaires :", "[jamais]"], 47.1, kicker="Réflexe 4", hl_t=W("jamais", 47.0), size=100)
sticker(S9, "carte-cadenas-secret", 40, 650, 620, 47.2, rot=-2)
tag(S9, 70, 1290, "Ni SMS, ni appel, ni message", W("SMS", 47.0), "", 36)
tag(S9, 70, 1370, "Ta banque ne te les demandera pas", W("banque", 49.0), "acc", 32)

# --- S10 · réflexe 5
cam(53.9, S10)
headline(S10, 280, ["Un don ? Une", "[association] connue"], 54.0, kicker="Réflexe 5", hl_t=W("association", 53.9), size=84)
sticker(S10, "bouclier-alerte", 60, 650, 480, 54.2, rot=-2)
tag(S10, 70, 1210, "Vérifie-la toi-même", W("toi-même", 53.9), "acc", 40)

# --- S11 · piégé ? pas de honte
cam(58.2, S11)
headline(S11, 280, ["Piégé ? Pas", "de [honte]"], 58.3, kicker="Si ça arrive", hl_t=W("honte", 58.2), size=104)
sticker(S11, "baton-priere", 60, 650, 320, 58.5, rot=-2)
tag(S11, 70, 1100, "Préviens ta banque vite", W("banque", 59.0), "", 38)
tag(S11, 70, 1180, "Signale l'escroquerie", W("signale", 58.2), "acc", 38)

# --- S12 · aide tes proches
cam(64.3, S12)
headline(S12, 280, ["Aide tes", "[proches]"], 64.4, kicker="Surtout les plus âgés", hl_t=W("proches", 64.3), size=110)
sticker(S12, "baton-aide-aine", 40, 650, 620, 64.6, rot=-2)
tag(S12, 70, 1230, "Une conversation peut tout éviter", W("conversation", 64.3), "acc", 34)

# --- S13 · question aux spectateurs
cam(69.2, S13)
headline(S13, 300, ["Quelle arnaque", "as-tu [croisée] ?"], 69.3, kicker="À ton tour", hl_t=W("croisée", 69.2), size=96)
sticker(S13, "baton-pense", 700, 880, 210, 69.6, rot=3)
cta = put(S13, 70, 760, CTA, "cta")
blur_in(cta, W("commentaire", 69.2) - 0.4, 14)
sfx("click", W("commentaire", 69.2) - 0.4, 0.8)
tag(S13, 70, 900, "Abonne-toi", W("abonne", 69.2), "acc", 48)

# --- fin en boucle
cam(72.7, S1)
bigword("La sagesse", W("sagesse", 72.7), 1.0, y=1260, size=120)
hit(W("sagesse", 72.7), 0.9)

# ================================================================ assemble
build(
    chapters=[("01", "Pourquoi", 0, 17.8), ("02", "Verset", 17.8, 30.5), ("03", "Réflexes", 30.5, 69.2), ("04", "Action", 69.2, DUR)],
    suppress=[(22.2, 26.7)],
)
