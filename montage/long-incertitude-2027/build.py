"""Vidéo longue « Aborder l'année qui vient avec sagesse plutôt qu'avec peur » (incertitude 2027) — style 02 en 16:9, ~10 min.
5 passages (séquence « Parole » identique), appel à s'abonner au milieu, plan de 20 minutes, 5 idées fausses, exemple (Nadia et Karim), récapitulatif.
Les temps sont lus dans transcript.json (voix fournie par l'utilisateur ; mots mal transcrits corrigés).

Lancer : python3 build.py   (puis hyperframes check et hyperframes render -q draft)
"""
import json
import os
import re
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "kit-style-02", "moteur"))
import style02 as s  # noqa: E402

THEME = {"brand": "Foi et Finances", "title": "Foi et Finances - Aborder l'année qui vient avec sagesse", "lang": "fr"}
COLS, ROWS = 10, 9
VOICE_END = 583.0
s.setup(here=HERE, duration=VOICE_END + 15.3, cols=COLS, rows=ROWS, fmt="16:9", theme=THEME)
from style02 import *  # noqa: E402,F401,F403

ST = [(c if r % 2 == 0 else COLS - 1 - c, r) for r in range(ROWS) for c in range(COLS)]
_n = [0]
SUP = []
_TR = json.load(open(os.path.join(HERE, "transcript.json"), encoding="utf-8"))


def _norm(x):
    return re.sub(r"[^\w]+", "", unicodedata.normalize("NFC", x.lower()))


def W(prefix, after=0.0, nth=0):
    """Début (en secondes) du n-ième mot commençant par `prefix`, après l'instant `after` (repli approximatif signalé)."""
    pn = _norm(prefix).rstrip("s")
    k = 0
    for w in _TR:
        if w["start"] >= after - 0.25 and pn in _norm(w["text"]):
            if k == nth:
                return round(w["start"], 2)
            k += 1
    import difflib
    cand = [w for w in _TR if after <= w["start"] <= after + 25]
    best = difflib.get_close_matches(_norm(prefix), [_norm(w["text"]) for w in cand], n=1, cutoff=0.55)
    if best:
        for w in cand:
            if _norm(w["text"]) == best[0]:
                print("  ~ repli", prefix, "->", w["text"], w["start"])
                return round(w["start"], 2)
    print("  ! absent", prefix, after)
    return round(after + 0.6, 2)


def nxt(t):
    stn = ST[_n[0]]
    _n[0] += 1
    cam(t, stn)
    return stn


def title(stn, lines, t, kicker, hl=None, size=80):
    size = min(size, 78 if len(lines) > 1 else 96)
    return headline(stn, 172, lines, t, kicker=kicker, hl_t=hl, size=size, x=80)


def stk(stn, name, px, py, w, t, rot=-2):
    return sticker(stn, name, px, py, w, t, rot=rot)


def tg(stn, y, text, t, cls="", size=40):
    return tag(stn, 80, y, text, t, cls, size)


def bw(text, t, dur=0.9, size=110):
    bigword(text, t, dur, y=720, size=size)


def m(k, word):
    return f'<em class="hl m{k}"><span>{word}</span><i></i></em>'


def parole(t_cam, ref_txt, t_ref, verse_html, t_text, t_end, marks, size=44, ref_y=830, ref_label=None):
    """Séquence « Parole », identique pour chaque passage ; sous-titres coupés pendant la citation."""
    verse_html = verse_html.replace(" »", "&nbsp;»").replace("« ", "«&nbsp;").replace(" ;", "&nbsp;;").replace(" :", "&nbsp;:")
    stn = nxt(t_cam)
    title(stn, ["La [Parole]"], t_cam + 0.1, "Ce que dit la Bible", hl=t_ref, size=84)
    tag(stn, 80, 350, ref_txt, t_ref, "acc", 46)
    sfx("spark", t_ref, 1.6)
    v = put(stn, 80, 450, f'<div class="h" style="font-size:{size}px;font-weight:700;line-height:1.25">{verse_html}</div>', "headline", "width:880px")
    blur_in(v, t_text - 0.1, 20)
    for k, mt in enumerate(marks):
        tween(f"#{v} .m{k} i", "scaleX: 0", 'scaleX: 1, duration: 0.45, ease: "power3.out"', mt)
    sticker(stn, "pupitre-parole", 1080, 260, 420, min(t_ref + 0.2, t_cam + 0.6), rot=2)
    sticker(stn, "livre-croix-ouvert", 1500, 520, 330, t_text + 0.4, rot=-3)
    ref(stn, 80, ref_y, (ref_label or ref_txt.upper()) + " · LSG 1910", t_ref + 0.4)
    SUP.append((t_text - 0.1, t_end))
    return stn




# ================================================================ 01 · Introduction
S = nxt(0.0)
title(S, ["Une année", "[incertaine] ?"], 0.1, "Prix, factures, impôts", hl=W("incertain", 0.0), size=88)
tg(S, 450, "Le budget de l'année prochaine", W("budget", 0.0), "", 34)
stk(S, "baton-nuage-inquiet", 1150, 200, 300, 0.8)

S = nxt(9.0)
title(S, ["Peur ou [sagesse] ?"], 9.1, "Quand l'avenir paraît flou", hl=W("sagesse", 9.0), size=92)
tg(S, 450, "Mettre de côté par peur", W("peur", 9.0), "", 34)
tg(S, 540, "Ou ne plus rien faire du tout", W("rien", 9.0), "acc", 34)
stk(S, "baton-soucieux", 1150, 230, 300, 9.7)

S = nxt(19.4)
title(S, ["Pas une vidéo", "[politique]"], 19.5, "Une chose très importante", hl=W("politique", 19.4), size=88)
tg(S, 450, "Aucune mesure défendue", W("mesure", 19.4), "", 34)
tg(S, 540, "Aucune prédiction", W("prédit", 19.4), "acc", 36)
stk(S, "balance-juste-coche", 1100, 260, 440, 20.1)

S = nxt(31.7)
title(S, ["Des [repères]", "solides"], 31.8, "Ce que la Bible donne", hl=W("repères", 31.7), size=96)
tg(S, 420, "Voir venir sans paniquer", W("voir", 33.5), "", 32)
tg(S, 500, "Préparer en avance", W("préparer", 31.7), "", 32)
tg(S, 580, "Ne pas tout attendre d'un seul appui", W("appui", 31.7), "", 30)
tg(S, 660, "Garder un cœur ferme", W("ferme", 31.7), "", 32)
tg(S, 740, "Planifier avec humilité", W("humilité", 31.7), "acc", 32)
stk(S, "boussole", 1150, 240, 420, 32.4)

S = nxt(44.5)
title(S, ["Au [programme]"], 44.6, "Dans cette vidéo", hl=45.1)
tg(S, 400, "5 passages", W("cinq", 44.5, 0), "", 38)
tg(S, 470, "5 principes", W("cinq", 44.5, 1), "", 38)
tg(S, 540, "Un plan de 20 minutes", W("plan", 44.5), "acc", 38)
tg(S, 610, "5 idées fausses", W("idées", 44.5), "", 38)
tg(S, 680, "Un exemple concret", W("exemple", 44.5), "", 38)
stk(S, "liste-cinq-etapes", 1100, 240, 380, 45.1, rot=-1)

S = nxt(54.3)
title(S, ["Reste jusqu'à", "[la fin]"], 54.4, "Le plus apaisant", hl=W("fin", 54.3), size=96)
tg(S, 450, "Le 4e principe calme l'inquiétude", W("calme", 54.3), "", 32)
tg(S, 540, "Un plan simple pour cette semaine", W("plan", 57.0), "acc", 34)
stk(S, "horloge-vingt-minutes", 1100, 240, 460, 55.0)

S = nxt(61.7)
title(S, ["Pas un conseil", "[personnalisé]"], 61.8, "Une précision importante", hl=W("personnalisé", 61.7), size=78)
tg(S, 450, "Ni financier, ni fiscal, ni d'investissement", W("fiscal", 61.7), "", 28)
tg(S, 540, "À adapter à ta situation", W("adaptes", 61.7), "acc", 36)
stk(S, "baton-pense", 1150, 230, 270, 62.4)
hit(W("personnalisé", 61.7), 0.8)

# ================================================================ 02 · Principe 1 : voir venir
S = nxt(72.1)
title(S, ["Principe 1 :", "voir venir sans [paniquer]"], 72.3, "Premier principe", hl=W("paniquer", 72.1), size=76)
tg(S, 450, "La prudence n'est pas la peur", W("prudence", 72.1), "acc", 36)
stk(S, "baton-ouvre-courrier-calme", 1100, 250, 440, 72.9)

parole(77.1, "Proverbes 22.3", W("Proverbes", 77.1),
       f"« L'homme prudent {m(0, 'voit le mal et se cache')}, mais les simples avancent et sont punis. »",
       80.6, 85.0, [W("voit", 80.6)], size=56, ref_label="PROVERBES 22.3")

S = nxt(85.3)
title(S, ["Regarder la réalité", "[en face]"], 85.4, "Ce que dit le verset", hl=W("face", 85.3), size=80)
tg(S, 450, "Pas vivre dans la crainte", W("crainte", 85.3), "", 34)
tg(S, 540, "Prendre les devants", W("devants", 85.3), "acc", 36)
stk(S, "baton-serein", 1100, 250, 380, 86.0)

S = nxt(94.1)
title(S, ["La prudence,", "pas la [peur]"], 94.2, "Elles se ressemblent de loin", hl=W("peur", 98.0), size=80)
tg(S, 450, "La peur paralyse ou précipite", W("paralyse", 94.1), "", 32)
tg(S, 540, "La prudence fait un petit pas", W("petit", 94.1), "acc", 32)
stk(S, "baton-patient-calme", 1100, 260, 380, 94.8)

S = nxt(104.2)
title(S, ["Préférer", "ne [pas savoir]"], 104.3, "Le signe", hl=W("savoir", 104.2), size=88)
tg(S, 450, "Éviter ses comptes et ses courriers", W("courriers", 104.2), "acc", 30)
stk(S, "baton-soucieux", 1150, 230, 300, 104.9)

S = nxt(110.4)
title(S, ["Regarder en [face],", "une fois"], 110.5, "Ce que tu peux changer", hl=W("face", 110.4), size=80)
tg(S, 420, "Ce que tu dois", W("dois", 110.4), "", 36)
tg(S, 500, "Ce que tu gagnes", W("gagnes", 110.4), "", 36)
tg(S, 580, "Ce que tu dépenses", W("dépenses", 110.4), "acc", 36)
stk(S, "baton-ouvre-courrier-calme", 1100, 250, 440, 111.1)

# ================================================================ 03 · Principe 2 : préparer
S = nxt(123.6)
title(S, ["Principe 2 :", "préparer en [avance]"], 123.9, "Deuxième principe", hl=W("avance", 123.6), size=80)
tg(S, 450, "Les périodes calmes préparent les difficiles", W("calmes", 123.6), "acc", 28)
stk(S, "baton-range-vivres-reserve", 1100, 240, 440, 124.3)

parole(130.1, "Genèse 41.36", W("Genèse", 130.1),
       f"« Ces vivres seront {m(0, 'en réserve')} pour le pays, pour les sept années de famine qui viendront dans le pays d'Égypte, afin que le pays ne soit pas détruit par la famine. »",
       134.2, 142.4, [W("réserve", 134.2)], size=46, ref_label="GENÈSE 41.36")

S = nxt(142.7)
title(S, ["Joseph :", "un plan [simple]"], 142.8, "Pas une prédiction", hl=W("simple", 142.7), size=88)
tg(S, 450, "Mettre de côté quand tout va bien", W("côté", 142.7), "", 32)
tg(S, 540, "Ne pas être pris au dépourvu", W("dépourvu", 142.7), "acc", 32)
stk(S, "bocal-reserve", 1150, 240, 330, 143.4)

S = nxt(154.2)
title(S, ["Une réserve,", "pas un manque de [foi]"], 154.3, "Gérer ce que Dieu confie", hl=W("foi", 154.2), size=72)
tg(S, 450, "Un petit montant régulier", W("petit", 156.0), "", 34)
tg(S, 540, "Mieux qu'un grand projet non tenu", W("tient", 154.2), "acc", 30)
stk(S, "baton-epargne", 1100, 250, 380, 154.9)

S = nxt(166.0)
title(S, ["« On verra [plus tard] »"], 166.1, "Le signe", hl=W("plus", 168.0), size=84)
tg(S, 450, "Tout dépenser ce qui rentre", W("dépenses", 166.0), "acc", 34)
stk(S, "baton-sans-plan", 1150, 230, 300, 166.7)

S = nxt(170.7)
title(S, ["Un petit montant", "chaque [mois]"], 170.8, "Ce que tu peux changer", hl=W("mois", 170.7), size=80)
tg(S, 450, "Même modeste", W("modeste", 170.7), "", 36)
tg(S, 540, "Dès que l'argent arrive", W("arrive", 170.7), "acc", 36)
stk(S, "virement-automatique", 1100, 260, 460, 171.4)

S = nxt(179.5)
title(S, ["Si cette vidéo", "t'[aide]…"], 179.6, "Un instant", hl=W("aide", 179.5))
tg(S, 450, "Abonne-toi", W("abonne", 179.5) + 0.2, "acc", 72)
tg(S, 600, "Chaque semaine, un principe biblique simple", W("chaque", 183.5) + 0.2, "", 34)
stk(S, "croix-verte", 1200, 280, 260, 180.2, rot=-3)
stk(S, "baton-lit-livre", 1520, 300, 300, 180.6, rot=2)
bw("Abonne-toi", W("abonne", 179.5) + 0.4, 1.0)

# ================================================================ 04 · Principe 3 : plusieurs appuis
S = nxt(188.3)
title(S, ["Principe 3 :", "pas un seul [appui]"], 188.6, "Troisième principe", hl=W("fragile", 188.3), size=80)
tg(S, 450, "Un seul revenu", W("revenu", 188.3), "", 36)
tg(S, 530, "Une seule habitude", W("habitude", 188.3), "", 36)
tg(S, 610, "Une seule solution : fragile", W("fragile", 188.3), "acc", 34)
stk(S, "tabouret-trois-pieds", 1150, 230, 400, 189.0)

parole(196.2, "Ecclésiaste 11.2", W("Ecclésiaste", 196.2),
       f"« Partage ton avoir {m(0, 'en sept ou même en huit parts')}, car tu ne sais pas quel malheur peut arriver sur la terre. »",
       199.7, 205.2, [W("sept", 199.7)], size=52, ref_label="ECCLÉSIASTE 11.2")

S = nxt(205.5)
title(S, ["Pas un conseil", "de [placement]"], 205.6, "Du bon sens", hl=W("placement", 205.5), size=84)
tg(S, 450, "Ne pas dépendre d'une seule chose", W("seule", 208.0), "", 32)
tg(S, 540, "Personne ne connaît l'avenir", W("avenir", 205.5), "acc", 34)
stk(S, "balance-juste-coche", 1100, 260, 440, 206.2)

S = nxt(214.6)
title(S, ["Selon ta [situation]"], 214.7, "Cela peut vouloir dire", hl=W("situation", 214.6), size=92)
tg(S, 420, "Ne pas dépendre d'une seule personne", W("personne", 214.6), "", 30)
tg(S, 500, "Quelques compétences en plus", W("compétences", 214.6), "", 32)
tg(S, 580, "Savoir à qui demander conseil", W("conseil", 214.6), "acc", 32)
stk(S, "baton-conseillers", 1100, 250, 500, 215.3)

S = nxt(225.3)
title(S, ["Pas tous tes œufs", "dans le même [panier]"], 225.4, "Sans te compliquer la vie", hl=W("panier", 225.3), size=68)
tg(S, 450, "Rien que tu ne comprends pas", W("comprends", 225.3), "acc", 32)
stk(S, "baton-pense", 1150, 230, 270, 226.0)

S = nxt(232.7)
title(S, ["Tout repose sur", "[un seul] élément"], 232.8, "Le signe", hl=W("seul", 234.0), size=76)
tg(S, 450, "Un salaire, une promesse", W("promesse", 232.7), "", 34)
tg(S, 540, "Aucun plan si elle disparaît", W("disparaît", 232.7), "acc", 32)
stk(S, "baton-soucieux", 1150, 230, 300, 233.4)

S = nxt(241.5)
title(S, ["Et si cela", "s'arrêtait [demain] ?"], 241.6, "Ce que tu peux changer", hl=W("demain", 241.5), size=76)
tg(S, 450, "Une seule piste concrète suffit", W("piste", 241.5), "acc", 32)
stk(S, "baton-choisit-une-piste", 1100, 250, 440, 242.2)

# ================================================================ 05 · Principe 4 : cœur ferme
S = nxt(250.7)
title(S, ["Principe 4 :", "un cœur [ferme]"], 251.0, "Celui qui calme l'inquiétude", hl=W("ferme", 250.7), size=88)
stk(S, "baton-coeur-ferme-pluie", 1100, 230, 440, 251.4)

parole(256.2, "Psaume 112.7", W("Psaume", 256.2),
       f"« Il ne craint point les mauvaises nouvelles ; {m(0, 'son cœur est ferme')}, il se confie en l'Éternel. »",
       259.9, 264.5, [W("ferme", 259.9)], size=56, ref_label="PSAUME 112.7")

S = nxt(264.8)
title(S, ["Sans que le cœur", "[s'effondre]"], 264.9, "Ce que dit le verset", hl=W("effondre", 264.8), size=80)
tg(S, 450, "Pas de vie sans mauvaises nouvelles", W("nouvelles", 264.8), "", 30)
tg(S, 540, "Confiance en Dieu, pas en l'économie", W("économie", 264.8), "acc", 30)
stk(S, "baton-coeur-ferme-pluie", 1100, 230, 440, 265.5)

S = nxt(274.9)
title(S, ["Une confiance", "qui se [nourrit]"], 275.0, "Chaque jour", hl=W("nourrit", 274.9), size=84)
tg(S, 420, "La prière", W("prière", 274.9), "", 36)
tg(S, 500, "La lecture de la Bible", W("lecture", 274.9), "", 36)
tg(S, 580, "L'église et les amis", W("amis", 274.9), "acc", 36)
stk(S, "baton-priere", 1100, 250, 400, 275.6)

S = nxt(286.2)
title(S, ["Préparer sans", "être [obsédé]"], 286.3, "Une autre manière de gérer", hl=W("obsédé", 286.2), size=84)
tg(S, 450, "Continuer à donner, aider, vivre", W("donner", 286.2), "", 32)
tg(S, 540, "Pas paralysé par le « et si »", W("paralysé", 286.2), "acc", 32)
stk(S, "baton-serein", 1100, 250, 380, 286.9)

S = nxt(296.8)
title(S, ["Les actualités", "[toute la journée]"], 296.9, "Le signe", hl=W("journée", 296.8), size=76)
tg(S, 450, "Plus tu lis, plus tu es inquiet", W("inquiet", 296.8), "acc", 32)
stk(S, "telephone-alerte", 1150, 230, 320, 297.5)

S = nxt(302.6)
title(S, ["Un moment [précis]", "par semaine"], 302.7, "Ce que tu peux changer", hl=W("précis", 302.6), size=76)
tg(S, 450, "Dix minutes de prière ou de lecture", W("dix", 302.6), "", 30)
tg(S, 540, "Tu gagnes de la paix", W("paix", 302.6), "acc", 36)
stk(S, "baton-pause-actualites", 1100, 250, 420, 303.3)

# ================================================================ 06 · Principe 5 : humilité
S = nxt(312.4)
title(S, ["Principe 5 :", "planifier avec [humilité]"], 312.7, "Celui qu'on oublie le plus", hl=W("humilité", 312.4), size=72)
stk(S, "baton-agenda-ouvert", 1100, 250, 440, 313.1)

parole(318.7, "Jacques 4.13-15", W("Jacques", 318.7),
       f"« Vous qui dites : aujourd'hui ou demain nous irons dans telle ville, nous y passerons une année, nous trafiquerons, et nous gagnerons, vous qui ne savez pas ce qui arrivera demain ! Vous devriez dire, au contraire : {m(0, 'si le Seigneur le veut')}, nous vivrons, et nous ferons ceci ou cela. »",
       323.0, 339.2, [W("Seigneur", 323.0)], size=38, ref_label="JACQUES 4.13-15")

S = nxt(339.5)
title(S, ["Planifier,", "avec [souplesse]"], 339.6, "Jacques ne l'interdit pas", hl=W("souplesse", 339.5), size=84)
tg(S, 450, "Savoir qu'on ne contrôle pas tout", W("contrôlons", 339.5), "", 30)
tg(S, 540, "Un plan tenu avec souplesse", W("souplesse", 339.5), "acc", 32)
stk(S, "baton-agenda-ouvert", 1100, 250, 440, 340.2)

S = nxt(348.7)
title(S, ["Une vraie", "[liberté]"], 348.8, "Pas besoin de tout prévoir", hl=W("liberté", 348.7), size=96)
tg(S, 450, "Faire ce qui est en ton pouvoir", W("pouvoir", 348.7), "", 32)
tg(S, 540, "Confier le reste à Dieu", W("confies", 348.7), "acc", 34)
stk(S, "main-grace-releve", 1100, 260, 420, 349.4)

S = nxt(357.8)
title(S, ["Irrité si", "rien ne [se passe] comme prévu"], 357.9, "Le signe", hl=W("irrité", 357.8), size=60)
tg(S, 450, "Comme si tout devait obéir à ton plan", W("obéir", 357.8), "acc", 30)
stk(S, "baton-poing-ferme", 1150, 230, 300, 358.5)

S = nxt(364.4)
title(S, ["« Si le Seigneur", "[le veut] »"], 364.5, "Ce que tu peux changer", hl=W("veut", 364.4), size=80)
tg(S, 450, "Une phrase à la fin de ton budget", W("phrase", 364.4), "", 30)
tg(S, 540, "Pas une formule magique, un rappel", W("magique", 364.4), "acc", 30)
stk(S, "baton-budget", 1100, 250, 440, 365.1)

# ================================================================ 07 · Plan de 20 minutes
S = nxt(375.9)
title(S, ["Le plan de", "[20 minutes]"], 376.0, "Passons à la pratique", hl=W("vingt", 375.9), size=96)
tg(S, 450, "Ce que je t'ai promis", W("promis", 375.9), "", 38)
tg(S, 540, "Une feuille, trois étapes", W("feuille", 375.9), "acc", 36)
stk(S, "horloge-vingt-minutes", 1100, 240, 460, 376.6)

S = nxt(382.1)
title(S, ["Étape 1 :", "deux [colonnes]"], 382.2, "5 minutes", hl=W("colonnes", 382.1), size=88)
tg(S, 450, "Ce qui t'inquiète pour l'année", W("inquiète", 382.1), "", 32)
tg(S, 540, "Ce qui dépend de toi, ou non", W("dépend", 382.1), "acc", 32)
stk(S, "feuille-deux-colonnes", 1100, 250, 400, 382.8)

S = nxt(389.8)
title(S, ["Étape 2 :", "trois [actions]"], 389.9, "10 minutes", hl=W("actions", 389.8), size=88)
tg(S, 420, "Le coût d'un mois essentiel", W("essentielles", 389.8), "", 32)
tg(S, 500, "Un petit montant régulier", W("régulier", 389.8), "", 32)
tg(S, 580, "Vérifier un contrat ou une facture", W("facture", 389.8), "acc", 30)
stk(S, "baton-trois-actions", 1100, 250, 440, 390.5)

S = nxt(402.3)
title(S, ["Étape 3 :", "[prier] et noter"], 402.4, "5 minutes", hl=W("prie", 402.3), size=88)
tg(S, 450, "Remettre à Dieu ce qui n'est pas à toi", W("remettant", 402.3), "", 30)
tg(S, 540, "Une date en janvier", W("janvier", 402.3), "acc", 36)
stk(S, "calendrier-point-fin-janvier", 1100, 260, 420, 403.0)

S = nxt(409.3)
title(S, ["En [couple],", "ensemble"], 409.4, "Si tu es marié", hl=W("conjoint", 409.3), size=92)
tg(S, 450, "Avancer dans le même sens", W("sens", 409.3), "acc", 34)
stk(S, "couple-plan-table", 1050, 250, 520, 410.0)

# ================================================================ 08 · Idées fausses
S = nxt(413.4)
title(S, ["Cinq [idées fausses]", "à éviter"], 413.5, "Attention", hl=W("idées", 413.4), size=84)
tg(S, 450, "Elles transforment ce message en poids", W("poids", 413.4), "acc", 30)
stk(S, "drapeau-rouge", 1150, 270, 300, 414.1)

S = nxt(418.6)
title(S, ["Idée fausse 1 :", "« Épargner, c'est [manquer de foi] »"], 418.7, "Non", hl=W("manquer", 418.6), size=56)
tg(S, 450, "Joseph a mis de côté", W("Joseph", 418.6), "", 34)
tg(S, 540, "Préparer n'est pas douter de Dieu", W("douter", 418.6), "acc", 30)
stk(S, "baton-epargne", 1100, 250, 380, 419.3)

S = nxt(427.5)
title(S, ["Idée fausse 2 :", "« Attendre [toutes les règles] »"], 427.6, "Non plus", hl=W("règles", 427.5), size=60)
tg(S, 450, "Certaines choses seront claires plus tard", W("tard", 427.5), "", 30)
tg(S, 540, "Faire ce qui est utile en toute situation", W("utile", 427.5), "acc", 28)
stk(S, "baton-attend", 1100, 250, 380, 428.2)

S = nxt(441.2)
title(S, ["Idée fausse 3 :", "« Plus j'épargne, [plus] je suis en sécurité »"], 441.3, "Pas tout à fait", hl=W("sécurité", 441.2), size=54)
tg(S, 450, "Une réserve aide", W("aide", 443.0), "", 34)
tg(S, 540, "La vraie sécurité n'est pas dans un compte", W("compte", 441.2), "acc", 28)
stk(S, "bocal-cadenas-reserve", 1100, 250, 380, 441.9)

S = nxt(452.0)
title(S, ["Idée fausse 4 :", "« Je ne peux [rien faire] »"], 452.1, "Si", hl=W("rien", 452.0), size=64)
tg(S, 430, "Tes dépenses", W("dépenses", 452.0), "", 36)
tg(S, 510, "Tes habitudes", W("habitudes", 452.0), "", 36)
tg(S, 590, "Tes décisions du jour", W("décisions", 452.0), "acc", 36)
stk(S, "baton-choisit-une-piste", 1100, 250, 440, 452.7)

S = nxt(462.4)
title(S, ["Idée fausse 5 :", "« Confiance = [rien de mal] »"], 462.5, "Non", hl=W("rien", 462.4), size=60)
tg(S, 450, "La Bible ne le promet pas", W("promet", 462.4), "", 34)
tg(S, 540, "Dieu est présent dans les difficultés", W("présent", 462.4), "acc", 30)
stk(S, "soleil-nuage", 1100, 250, 420, 463.1)

S = nxt(471.4)
title(S, ["Situation [urgente] ?"], 471.5, "Une précision importante", hl=W("urgente", 471.4), size=92)
tg(S, 430, "Un loyer impayé, des dettes", W("loyer", 471.4), "", 32)
tg(S, 510, "Un conseiller en budget", W("conseiller", 471.4), "", 34)
tg(S, 590, "Une association spécialisée", W("association", 471.4), "acc", 34)
stk(S, "couple-conseiller-table", 1050, 250, 560, 472.1)

S = nxt(482.5)
title(S, ["Pense à un [marin]"], 482.6, "Une image", hl=W("marin", 482.5), size=96)
tg(S, 450, "Il ne contrôle pas la mer", W("mer", 482.5), "", 34)
tg(S, 540, "Il vérifie, regarde, ajuste", W("ajuste", 482.5), "acc", 34)
stk(S, "marin-ajuste-voile", 1100, 250, 440, 483.2)

# ================================================================ 09 · Exemple
S = nxt(492.1)
title(S, ["Un exemple :", "[Nadia] et Karim"], 492.2, "Prenons", hl=W("Nadia", 492.1), size=84)
tg(S, 450, "Inquiets pour le budget de l'année", W("inquiets", 492.1), "", 30)
tg(S, 540, "Chacun garde ses doutes pour lui", W("doutes", 492.1), "acc", 30)
stk(S, "couple-table-cafe-comptes", 1000, 260, 640, 492.8)

S = nxt(500.6)
title(S, ["Un soir :", "le [plan]"], 500.7, "20 minutes", hl=W("plan", 500.6), size=92)
tg(S, 450, "Ce qui les inquiète", W("inquiète", 500.6), "", 34)
tg(S, 540, "Ce qui dépend d'eux, ou non", W("dépend", 500.6), "acc", 32)
stk(S, "couple-plan-table", 1050, 250, 520, 501.3)

S = nxt(507.2)
title(S, ["Trois [actions]"], 507.3, "Ce qu'ils choisissent", hl=W("actions", 507.2), size=96)
tg(S, 420, "Relire leurs abonnements", W("abonnements", 507.2), "", 32)
tg(S, 500, "Un petit montant chaque mois", W("mois", 507.2), "", 32)
tg(S, 580, "Refaire le point en janvier", W("janvier", 507.2), "acc", 32)
stk(S, "baton-trois-actions", 1100, 250, 440, 507.9)

S = nxt(517.0)
title(S, ["Plus [sereins]"], 517.1, "Quelques semaines plus tard", hl=W("sereins", 517.0), size=100)
tg(S, 450, "Rien n'a changé dans l'actualité", W("actualité", 517.0), "", 30)
tg(S, 540, "Ils savent où ils en sont", W("savent", 517.0), "acc", 32)
stk(S, "couple-heureux", 1050, 250, 520, 517.7)

S = nxt(524.7)
title(S, ["Ce qu'ils n'ont", "[pas fait]"], 524.8, "Remarque", hl=W("fait", 524.7), size=84)
tg(S, 420, "Pas de panique", W("panique", 524.7), "", 34)
tg(S, 500, "Pas de décision brusque", W("brusque", 524.7), "", 34)
tg(S, 580, "Pas de dépense par peur", W("peur", 524.7), "acc", 34)
stk(S, "couple-prie-ensemble", 1050, 250, 520, 525.4)

S = nxt(532.7)
title(S, ["Un [exemple],", "pas un témoignage"], 532.8, "À retenir", hl=W("exemple", 532.7), size=78)
tg(S, 450, "Aucune méthode ne garantit un résultat", W("garantit", 532.7), "acc", 30)
stk(S, "colombe", 1100, 280, 300, 533.4, rot=3)

# ================================================================ 10 · Récapitulatif et action
S = nxt(538.6)
title(S, ["L'[essentiel]"], 538.7, "Retenons", hl=539.0, size=96)
stk(S, "livre-croix-ouvert", 1050, 300, 420, 538.8, rot=-3)

S = nxt(540.4)
title(S, ["Cinq [principes]"], 540.5, "À retenir", hl=541.0, size=96)
tg(S, 420, "1 · Voir venir sans paniquer", W("voir", 540.4), "", 30)
tg(S, 500, "2 · Préparer en avance", W("préparer", 540.4), "", 30)
tg(S, 580, "3 · Pas un seul appui", W("appui", 540.4), "", 30)
tg(S, 660, "4 · Garder un cœur ferme", W("ferme", 540.4), "", 30)
tg(S, 740, "5 · Planifier avec humilité", W("humilité", 540.4), "acc", 30)
stk(S, "liste-cinq-etapes", 1250, 260, 400, 541.1, rot=-1)

S = nxt(551.1)
title(S, ["Cinq principes,", "cinq [passages]"], 551.2, "Rappel", hl=W("passage", 551.1), size=84)
tg(S, 420, "L'homme prudent qui voit venir", W("prudent", 551.1), "", 30)
tg(S, 500, "Les vivres de Joseph", W("vivres", 551.1), "", 30)
tg(S, 580, "Les parts partagées", W("parts", 551.1), "", 30)
tg(S, 660, "Le cœur ferme", W("ferme", 551.1), "", 30)
tg(S, 740, "« Si le Seigneur le veut »", W("Seigneur", 551.1), "acc", 30)
stk(S, "couple-lit-bible", 1200, 260, 520, 551.8)

S = nxt(560.8)
title(S, ["Simple,", "avec [calme]"], 560.9, "Aucune ne demande de tout comprendre", hl=W("calme", 560.8), size=88)
tg(S, 450, "Un peu de calme", W("calme", 560.8), "", 36)
tg(S, 540, "Un peu de confiance", W("confiance", 560.8), "acc", 36)
stk(S, "baton-patient-calme", 1100, 260, 380, 561.5)

S = nxt(568.2)
title(S, ["Cette semaine :", "le [plan]"], 568.3, "Ton action", hl=W("plan", 568.2), size=90)
tg(S, 440, "Ce qui t'inquiète", W("inquiète", 568.2), "", 36)
tg(S, 520, "Trois actions", W("actions", 568.2), "", 36)
tg(S, 600, "Une date en janvier", W("janvier", 568.2), "acc", 36)
stk(S, "horloge-vingt-minutes", 1050, 250, 440, 568.9)

S = nxt(573.8)
title(S, ["Quel principe", "te manque le [plus] ?"], 573.9, "Et toi", hl=W("manque", 573.8), size=76)
stk(S, "baton-pense", 1150, 230, 260, 574.5)
cta = put(S, 80, 470, '<svg viewBox="0 0 120 100"><path d="M10 12 h100 a8 8 0 0 1 8 8 v46 a8 8 0 0 1 -8 8 h-58 l-22 20 v-20 h-20 a8 8 0 0 1 -8 -8 v-46 a8 8 0 0 1 8 -8 z"/></svg>Réponds en commentaire', "cta")
blur_in(cta, W("commentaire", 573.8) - 0.6, 14)
sfx("click", W("commentaire", 573.8) - 0.6, 0.8)
tg(S, 620, "Abonne-toi", W("abonne", 580.3), "acc", 56)

cam(VOICE_END + 0.2, "all")

# ================================================================ assemble
build(
    chapters=[("01", "Introduction", 0, 72.1), ("02", "Principes 1 et 2", 72.1, 188.3), ("03", "Principes 3 à 5", 188.3, 375.9),
              ("04", "Plan et idées fausses", 375.9, 492.1), ("05", "Exemple", 492.1, 538.6), ("06", "À retenir", 538.6, DUR)],
    suppress=SUP + [(VOICE_END + 0.3, DUR)],
    endcard={"kicker": "Abonne-toi", "title": "Foi et [Finances]", "button": "S'abonner",
             "stickers": [("livre-croix-ferme", 140, 620, 320, -6), ("baton-priere", 1560, 560, 240, 4)]},
    endcard_t=VOICE_END + 0.8,
)
