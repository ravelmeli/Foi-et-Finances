"""Short « Les phrases sur l'argent que tu dois arrêter de répéter » (Proverbes 18.21) — style 02, 9:16.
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

THEME = {"brand": "Foi et Finances", "title": "Foi et Finances - Les phrases sur l'argent que tu dois arrêter de répéter", "lang": "fr"}
COLS, ROWS = 3, 15
s.setup(here=HERE, duration=81.23, cols=COLS, rows=ROWS, theme=THEME)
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



L = [0.0, 8.3, 12.0, 18.1, 23.2, 28.9, 36.2, 38.8, 44.9, 50.3, 54.9, 60.9, 66.6, 70.9, 74.7, 78.2]

cam(L[0], SC[0])
sticker(SC[0], 'baton-bulles-negatives', 20, 650, 380, 0.0, rot=-2, instant=True)
headline(SC[0], 280, ['Ces phrases', 'qui [pèsent]'], L[0]+0.1, kicker="Sur l'argent", hl_t=W("lourd", 0.0, 0), size=110)
bigword('Une phrase à changer', L[1]+1.0, 1.0, y=1260, size=84)
hit(L[1]+1.0+0.4, 0.9)

cam(L[2], SC[1])
headline(SC[1], 280, ['Ce que tu', '[répètes]'], L[2]+0.1, kicker='Les mots orientent tes choix', hl_t=W("répètes", L[2], 0), size=112)
sticker(SC[1], 'baton-nul-decourage', 60, 650, 380, L[2]+0.3, rot=-2)
tag(SC[1], 70, 1130, "Tu cesses d'essayer", W("essayer", L[2], 0), 'acc', 40)

cam(L[3], SC[2])
headline(SC[2], 280, ['Le pouvoir', 'des [mots]'], L[3]+0.1, kicker='Livre des Proverbes', hl_t=W("Proverbes", L[3], 0), size=108)
verse = "«&nbsp;La mort et la vie sont " + m(0, "au pouvoir de la langue") + " ; quiconque l'aime en mangera les fruits.&nbsp;»"
verse_block(SC[2], 'Proverbes 18.21', W("Proverbes", L[3]), verse, L[4], [W("pouvoir", L[4], 0)], size=54, ref_label='PROVERBES 18.21')
sticker(SC[2], "livre-croix-ouvert", 60, 1090, 320, L[3]+0.7, rot=-3)
sticker(SC[2], "croix-verte", 600, 1100, 190, L[4]+3.0, rot=4)

cam(L[5], SC[3])
headline(SC[3], 280, ['Pas une formule', '[magique]'], L[5]+0.1, kicker='Attention', hl_t=W("magique", L[5], 0), size=100)
sticker(SC[3], 'baton-pense', 60, 650, 300, L[5]+0.3, rot=-2)
tag(SC[3], 70, 1050, 'Les mots nourrissent des habitudes', W("habitudes", L[5], 0), 'acc', 30)

cam(L[6], SC[4])
headline(SC[4], 280, ['Cinq [phrases]', 'à arrêter'], L[6]+0.1, kicker='Voici', hl_t=W("phrases", L[6], 0), size=108)
counter(SC[4], 70, 640, 0, 5, L[6]+0.3, 1.0, ' phrases', 140)
sticker(SC[4], 'liste-cinq-etapes', 480, 880, 480, L[6]+0.3, rot=-2)

cam(L[7], SC[5])
headline(SC[5], 280, ['« Je suis', '[nul] »'], L[7]+0.1, kicker='Phrase 1', hl_t=W("nul", L[7], 0), size=118)
sticker(SC[5], 'baton-nul-decourage', 60, 650, 380, L[7]+0.3, rot=-2)
tag(SC[5], 70, 1130, "On apprend l'argent", W("apprend", L[7], 0), '', 40)
tag(SC[5], 70, 1210, 'Comme un métier', W("métier", L[7], 0), 'acc', 40)

cam(L[8], SC[6])
headline(SC[6], 280, ['« [Jamais] »'], L[8]+0.1, kicker='Phrase 2', hl_t=W("jamais", L[8], 0), size=130)
sticker(SC[6], 'baton-jamais-mur', 60, 650, 420, L[8]+0.3, rot=-2)
tag(SC[6], 70, 1130, 'Un petit pas régulier', W("régulier", L[8], 0), '', 40)
tag(SC[6], 70, 1210, 'Mieux que le découragement', W("découragement", L[8], 0), 'acc', 32)

cam(L[9], SC[7])
headline(SC[7], 280, ['« Les riches,', 'tous [malhonnêtes] »'], L[9]+0.1, kicker='Phrase 3', hl_t=W("malhonnêtes", L[9], 0), size=82)
sticker(SC[7], 'baton-coeur-ferme-riches', 60, 650, 460, L[9]+0.3, rot=-2)
tag(SC[7], 70, 1150, "C'est faux", W("faux", L[9], 0), '', 44)
tag(SC[7], 70, 1230, 'Cela ferme ton cœur', W("ferme", L[9], 0), 'acc', 40)

cam(L[10], SC[8])
headline(SC[8], 280, ['« Toujours', '[pauvre] »'], L[10]+0.1, kicker='Phrase 4', hl_t=W("pauvre", L[10], 0), size=116)
sticker(SC[8], 'baton-soucieux', 60, 650, 320, L[10]+0.3, rot=-2)
tag(SC[8], 70, 1130, "Ta situation n'est pas ton identité", W("identité", L[10], 0), 'acc', 30)

cam(L[11], SC[9])
headline(SC[9], 280, ['« Pas les', '[moyens] »'], L[11]+0.1, kicker='Phrase 5', hl_t=W("moyens", L[11], 0), size=118)
sticker(SC[9], 'baton-pas-les-moyens', 60, 650, 400, L[11]+0.3, rot=-2)
tag(SC[9], 70, 1130, '« Pas ma priorité »', W("priorité", L[11], 0), '', 40)
tag(SC[9], 70, 1210, 'Tu retrouves la maîtrise', W("maîtrise", L[11], 0), 'acc', 36)

cam(L[12], SC[10])
headline(SC[10], 280, ['Un pas', 'à la [fois]'], L[12]+0.1, kicker='La phrase à garder', hl_t=W("pas", L[12], 0), size=112)
sticker(SC[10], 'baton-apprend-un-pas', 60, 650, 340, L[12]+0.3, rot=-2)
tag(SC[10], 70, 1130, '« Je peux apprendre »', W("apprendre", L[12], 0), 'acc', 42)

cam(L[13], SC[11])
headline(SC[11], 280, ['Dis-la,', 'puis [agis]'], L[13]+0.1, kicker="Aujourd'hui", hl_t=W("agis", L[13], 0), size=116)
sticker(SC[11], 'baton-apprend-un-pas', 60, 650, 340, L[13]+0.3, rot=-2)
tag(SC[11], 70, 1130, 'Ouvre ton budget', W("budget", L[13], 0), 'acc', 44)

cam(L[14], SC[12])
headline(SC[12], 300, ['Quelle phrase', 'te [parle] ?'], L[14]+0.1, kicker='À ton tour', hl_t=W("phrase", L[14], 0), size=100)
cta = put(SC[12], 70, 760, CTA, "cta")
blur_in(cta, W("commentaire", L[14]) - 0.4, 14)
sfx("click", W("commentaire", L[14]) - 0.4, 0.8)
tag(SC[12], 70, 900, "Abonne-toi", W("abonne", L[14]), "acc", 48)
sticker(SC[12], "baton-pense", 700, 880, 210, L[14]+0.4, rot=3)

cam(L[15], SC[0])
bigword('Tes mots guident', W("guident", L[15]), 1.0, y=1260, size=120)
hit(W("guident", L[15]), 0.9)

build(
    chapters=[('01', 'Mots', 0, 18.1), ('02', 'Verset', 18.1, 36.2), ('03', 'Phrases', 36.2, 74.7), ('04', 'Action', 74.7, 83)],
    suppress=[(L[4], L[5]-0.1), (W("guident", L[15]), DUR)],
)
