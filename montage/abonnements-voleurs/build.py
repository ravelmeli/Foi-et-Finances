"""Short « Les abonnements qui volent ton argent chaque mois » (Proverbes 24.3-4) — style 02, 9:16, ~77 s.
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

THEME = {"brand": "Foi et Finances", "title": "Foi et Finances - Les abonnements qui volent ton argent chaque mois", "lang": "fr"}
COLS, ROWS = 3, 15
s.setup(here=HERE, duration=77.0, cols=COLS, rows=ROWS, theme=THEME)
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
sticker(S1, "telephone-abonnements-icones", 20, 650, 640, 0.0, rot=-2, instant=True)
headline(S1, 300, ["Tes [abonnements]", "chaque mois"], 0.0, kicker="Sans y penser", hl_t=W("abonnements", 0.0), size=92)
bigword("Dix minutes", 4.0, 1.0, y=1260, size=110)
hit(4.4, 0.9)

# --- S2 · peu, mais bout à bout
cam(7.5, S2)
headline(S2, 280, ["Des [centaines]", "d'euros par an"], 7.6, kicker="Bout à bout", hl_t=W("centaines", 7.5), size=96)
sticker(S2, "calendrier-prelevements-repetes", 40, 650, 620, 7.8, rot=-2)
tag(S2, 70, 1250, "Sept euros par-ci", W("7", 8.5), "", 40)
tag(S2, 70, 1330, "Dix euros par-là", W("10", 9.5), "acc", 40)

# --- S3 · le verset (Proverbes 24.3-4)
cam(14.8, S3)
headline(S3, 280, ["Une maison", "[s'élève]"], 14.9, kicker="Livre des Proverbes", hl_t=W("sagesse", 19.4), size=108)
verse = "«&nbsp;C'est par la sagesse qu'une maison s'élève, et par l'intelligence qu'elle s'affermit ; c'est " + m(0, "par la science") + " que les chambres se remplissent de tous les biens précieux et agréables.&nbsp;»"
verse_block(S3, "Proverbes 24.3-4", W("Proverbes", 14.8), verse, 19.6, [W("science", 19.5)], size=46, ref_label="PROVERBES 24.3-4", ref_y=1450)
sticker(S3, "livre-croix-ouvert", 60, 1130, 280, 15.4, rot=-3)
sticker(S3, "croix-verte", 640, 1140, 170, 28.0, rot=4)

# --- S4 · connaître
cam(28.1, S4)
headline(S4, 280, ["Savoir où", "[part] l'argent"], 28.2, kicker="Connaître ta maison", hl_t=W("connaître", 28.1), size=100)
sticker(S4, "loupe-depenses", 40, 650, 560, 28.4, rot=-2)
tag(S4, 70, 1250, "La science, c'est connaître", W("science", 28.1), "acc", 38)

# --- S5 · l'exercice de dix minutes
cam(33.0, S5)
headline(S5, 280, ["L'exercice de", "[dix minutes]"], 33.1, kicker="Voici", hl_t=W("exercice", 33.0), size=96)
counter(S5, 70, 640, 0, 10, 33.3, 1.0, " minutes", 140)
sticker(S5, "baton-sablier", 560, 900, 320, 33.6, rot=3)

# --- S6 · étape 1
cam(35.5, S6)
headline(S6, 280, ["Ouvre tes", "[relevés]"], 35.6, kicker="Étape 1", hl_t=W("relevés", 35.5), size=116)
sticker(S6, "releve-loupe-lignes", 40, 650, 620, 35.8, rot=-2)
tag(S6, 70, 1270, "Les trois derniers mois", W("3", 35.5), "acc", 40)

# --- S7 · étape 2
cam(38.6, S7)
headline(S7, 280, ["Repère ce qui", "[revient]"], 38.7, kicker="Étape 2", hl_t=W("reviennent", 38.6), size=104)
sticker(S7, "calendrier-prelevement", 40, 650, 560, 38.9, rot=-2)
tag(S7, 70, 1250, "Chaque mois", W("mois", 39.6), "", 40)
tag(S7, 70, 1330, "Ou chaque année", W("année", 38.6), "acc", 40)

# --- S8 · étape 3
cam(42.6, S8)
headline(S8, 280, ["Trois", "[questions]"], 42.7, kicker="Étape 3", hl_t=W("questions", 42.6), size=116)
sticker(S8, "baton-trois-cases-verifie", 40, 650, 400, 42.9, rot=-2)
tag(S8, 70, 1100, "Utilisé ce mois-ci ?", W("utilisé", 42.6), "", 38)
tag(S8, 70, 1180, "M'apporte-t-il vraiment quelque chose ?", W("apporte", 42.6), "", 30)
tag(S8, 70, 1260, "Vaut-il son prix ?", W("prix", 42.6), "acc", 40)

# --- S9 · résilie
cam(50.5, S9)
headline(S9, 280, ["Un non ?", "[Résilie]"], 50.6, kicker="Étape 4", hl_t=W("résilie", 50.5), size=124)
sticker(S9, "ciseaux-coupe-abonnement", 40, 650, 620, 50.8, rot=-2)

# --- S10 · essais gratuits
cam(53.7, S10)
headline(S10, 280, ["Les essais", "[gratuits]"], 53.8, kicker="Attention", hl_t=W("gratuits", 53.7), size=112)
sticker(S10, "calendrier-mois", 60, 650, 460, 54.0, rot=-2)
tag(S10, 70, 1220, "Ils deviennent payants", W("transforment", 53.7), "", 38)
tag(S10, 70, 1300, "Un rappel dans ton agenda", W("rappel", 53.7), "acc", 38)

# --- S11 · garde ce qui sert
cam(59.7, S11)
headline(S11, 280, ["Garde ce qui", "[sert] vraiment"], 59.8, kicker="Trie", hl_t=W("sert", 59.7), size=96)
sticker(S11, "baton-serein", 60, 650, 320, 60.0, rot=-2)
tag(S11, 70, 1100, "Ta vie, ta famille", W("famille", 59.7), "", 40)
tag(S11, 70, 1180, "Ta foi", W("foi", 59.7), "acc", 44)

# --- S12 · l'argent libéré
cam(64.9, S12)
headline(S12, 280, ["L'argent", "[libéré]"], 65.0, kicker="Avec intention", hl_t=W("libéré", 64.9), size=120)
sticker(S12, "tirelire-economies", 40, 650, 560, 65.2, rot=-2)
tag(S12, 70, 1260, "Une réserve", W("réserve", 64.9), "", 40)
tag(S12, 70, 1340, "Une dette remboursée", W("remboursement", 64.9), "", 38)
tag(S12, 70, 1420, "Un don", W("don", 66.5), "acc", 44)

# --- S13 · question aux spectateurs
cam(70.5, S13)
headline(S13, 300, ["Combien en", "as-tu [trouvé] ?"], 70.6, kicker="À ton tour", hl_t=W("trouvés", 70.5), size=100)
sticker(S13, "baton-pense", 700, 880, 210, 70.9, rot=3)
cta = put(S13, 70, 760, CTA, "cta")
blur_in(cta, W("commentaire", 70.5) - 0.4, 14)
sfx("click", W("commentaire", 70.5) - 0.4, 0.8)
tag(S13, 70, 900, "Abonne-toi", W("abonne", 70.5), "acc", 48)

# --- fin en boucle
cam(74.0, S1)
bigword("Le diriger", W("diriger", 74.0), 1.0, y=1260, size=120)
hit(W("diriger", 74.0), 0.9)

# ================================================================ assemble
build(
    chapters=[("01", "Piège", 0, 14.8), ("02", "Verset", 14.8, 33.0), ("03", "Exercice", 33.0, 70.5), ("04", "Action", 70.5, DUR)],
    suppress=[(19.6, 28.0)],
)
