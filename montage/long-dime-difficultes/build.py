"""Vidéo longue « Comment donner la dîme quand on a des difficultés financières » — style 02 en 16:9, ~10 min.
5 passages (séquence « Parole » identique), appel à s'abonner au milieu, 5 étapes, 5 pièges, exemple (Sandra et Marc, illustration), récapitulatif.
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

THEME = {"brand": "Foi et Finances", "title": "Foi et Finances - Donner la dîme quand on a des difficultés financières", "lang": "fr"}
COLS, ROWS = 10, 9
VOICE_END = 566.12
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




LT = [0.0, 10.94, 21.44, 28.06, 33.84, 43.32, 50.62, 62.24, 63.12, 67.42, 75.48, 82.76, 88.42, 96.28, 105.85, 110.81, 118.41, 124.69, 133.65, 138.85, 146.41, 155.19, 160.85, 166.21, 172.95, 176.95, 186.81, 190.73, 195.51, 200.49, 208.83, 213.31, 219.37, 227.49, 232.73, 240.07, 245.01, 251.95, 256.21, 262.13, 267.33, 274.53, 278.97, 283.41, 288.13, 293.61, 300.13, 305.01, 313.09, 318.41, 326.89, 331.75, 337.39, 348.43, 353.37, 365.67, 371.29, 377.51, 385.53, 392.67, 398.89, 406.13, 413.23, 422.78, 426.56, 439.7, 446.52, 452.16, 458.66, 460.26, 470.02, 476.02, 482.18, 489.06, 494.74, 499.06, 505.64, 512.06, 513.46, 525.94, 530.48, 544.52, 550.9, 556.16, 559.6, 562.96]


def lt(n):
    """Début (s) de la ligne n (à partir de 1) du script."""
    return LT[n - 1]


# ================================================================ 01 · Introduction
S = nxt(0.0)
title(S, ["La [dîme],", "et les fins de mois"], 0.1, "Faut-il donner quand on n'a presque rien ?", hl=W("dîme", 0.0), size=84)
tg(S, 450, "Un dilemme vécu en silence", W("silence", 0.0), "acc", 34)
stk(S, "baton-dilemme-don", 1150, 150, 300, 0.8)

S = nxt(lt(2))
title(S, ["Honorer Dieu,", "ou payer le [loyer] ?"], lt(2) + 0.1, "D'un côté, de l'autre", hl=W("loyer", lt(2)), size=80)
tg(S, 450, "Le loyer, les courses, les factures", W("factures", lt(2)), "", 32)
tg(S, 540, "Si je ne donne pas, je suis coupable", W("coupable", lt(2)), "acc", 30)
stk(S, "baton-soucieux", 1150, 230, 300, lt(2) + 0.7)

S = nxt(lt(3))
title(S, ["Un tiraillement", "qui [épuise]"], lt(3) + 0.1, "Ce que beaucoup vivent", hl=W("épuise", lt(3)), size=84)
tg(S, 450, "La peur d'être jugé", W("jugé", lt(3)), "", 34)
tg(S, 540, "Ou de devoir s'expliquer", W("expliquer", lt(3)), "acc", 34)
stk(S, "baton-tiraille", 1150, 230, 300, lt(3) + 0.7)

S = nxt(lt(4))
title(S, ["Pas de [pression]"], lt(4) + 0.1, "Cette vidéo", hl=W("pression", lt(4)), size=96)
tg(S, 450, "Voir clair, avec la Bible", W("Bible", lt(4)), "", 34)
tg(S, 540, "Et avec sagesse", W("sagesse", lt(4)), "acc", 36)
stk(S, "baton-serein", 1150, 230, 300, lt(4) + 0.7)

S = nxt(lt(5))
title(S, ["Au [programme]"], lt(5) + 0.1, "Dans cette vidéo", hl=lt(5) + 0.6)
tg(S, 400, "5 passages sur le don", W("cinq", lt(5), 0), "", 36)
tg(S, 470, "5 étapes pratiques", W("cinq", lt(5), 1), "", 36)
tg(S, 540, "Les pièges à éviter", W("pièges", lt(5)), "", 36)
tg(S, 610, "Un exemple", W("exemple", lt(5)), "acc", 38)
stk(S, "liste-cinq-etapes", 1100, 240, 380, lt(5) + 0.7, rot=-1)

S = nxt(lt(6))
title(S, ["Reste jusqu'à", "[la fin]"], lt(6) + 0.1, "Une manière très simple", hl=W("fin", lt(6)), size=96)
tg(S, 450, "Même avec un tout petit budget", W("petit", lt(6)), "", 30)
tg(S, 540, "La phrase qui enlève la culpabilité", W("phrase", lt(6)), "acc", 30)
stk(S, "baton-delivre-culpabilite", 1100, 200, 340, lt(6) + 0.7)

S = nxt(lt(7))
title(S, ["Pas un conseil", "[personnalisé]"], lt(7) + 0.1, "Une précision importante", hl=W("personnalisé", lt(7)), size=78)
tg(S, 450, "Ni financier, ni pastoral", W("pastoral", lt(7)), "", 32)
tg(S, 540, "À adapter, avec ton conjoint et ton pasteur", W("adaptes", lt(7)), "acc", 28)
stk(S, "baton-pense", 1150, 230, 270, lt(7) + 0.7)
hit(W("personnalisé", lt(7)), 0.8)

# ================================================================ 02 · Passage 1 : Lévitique 27.30
parole(lt(9), "Lévitique 27.30", W("Lévitique", lt(9)),
       "« Toute dîme de la terre, soit des productions du sol, soit des fruits des arbres, " + m(0, "appartient à l'Éternel") + " ; c'est une chose consacrée à l'Éternel. »",
       lt(10), lt(11) - 0.2, [W("appartient", lt(10))], size=46, ref_label="LÉVITIQUE 27.30")

S = nxt(lt(11))
title(S, ["La dîme,", "c'est le [dixième]"], lt(11) + 0.1, "Ce que dit le passage", hl=W("dixième", lt(11)), size=84)
tg(S, 450, "Une part des récoltes", W("récoltes", lt(11)), "", 34)
tg(S, 540, "Reconnaître que tout vient de Dieu", W("vient", lt(11)), "acc", 30)
stk(S, "panier-offrande", 1100, 250, 440, lt(11) + 0.7)

S = nxt(lt(12))
title(S, ["Une [déclaration]"], lt(12) + 0.1, "Avant d'être une règle", hl=W("déclaration", lt(12)), size=92)
tg(S, 450, "Ce que j'ai, je l'ai reçu", W("reçu", lt(12)), "acc", 36)
stk(S, "main-ouverte-confiance", 1100, 300, 420, lt(12) + 0.7)

S = nxt(lt(13))
title(S, ["Un acte de [foi]"], lt(13) + 0.1, "Quand tu donnes", hl=W("foi", lt(13)), size=96)
tg(S, 450, "Dieu, tu es la source", W("source", lt(13)), "", 34)
tg(S, 540, "Je te fais confiance", W("confiance", lt(13)), "acc", 36)
stk(S, "baton-priere", 1150, 230, 300, lt(13) + 0.7)

S = nxt(lt(14))
title(S, ["Des avis", "[différents]"], lt(14) + 0.1, "Chez les chrétiens", hl=W("avis", lt(14)), size=88)
tg(S, 450, "Un dixième fixe", W("fixe", lt(14)), "", 36)
tg(S, 540, "Un point de départ", W("départ", lt(14)), "acc", 36)
stk(S, "balance-juste-coche", 1100, 260, 440, lt(14) + 0.7)

S = nxt(lt(15))
title(S, ["[Honorer] Dieu", "avec ce qu'on a"], lt(15) + 0.1, "L'idée centrale", hl=W("honorer", lt(15)), size=84)
stk(S, "main-ouverte-don", 1100, 260, 440, lt(15) + 0.7)

S = nxt(lt(16))
title(S, ["Jamais une [pression]"], lt(16) + 0.1, "Dans la Bible", hl=W("pression", lt(16)), size=88)
tg(S, 450, "Une réponse de reconnaissance", W("reconnaissance", lt(16)), "acc", 32)
stk(S, "baton-donne", 1150, 230, 300, lt(16) + 0.7)

S = nxt(lt(17))
title(S, ["Étape 1 :", "ta [conviction]"], lt(17) + 0.1, "Première étape", hl=W("conviction", lt(17)), size=88)
tg(S, 450, "Lis, prie", W("prie", lt(17)), "", 36)
tg(S, 540, "Parle à quelqu'un de confiance", W("confiance", lt(17)), "acc", 32)
stk(S, "baton-lit-livre", 1100, 250, 400, lt(17) + 0.7)

S = nxt(lt(18))
title(S, ["Pourquoi", "je veux [donner] ?"], lt(18) + 0.1, "Pose-toi la question", hl=W("donner", lt(18)), size=84)
tg(S, 450, "Amour et reconnaissance", W("reconnaissance", lt(18)), "", 34)
tg(S, 540, "Ou peur d'être puni ?", W("puni", lt(18)), "acc", 34)
stk(S, "baton-pense", 1150, 230, 270, lt(18) + 0.7)

# ================================================================ 03 · Passage 2 : Malachie 3.10
parole(lt(19), "Malachie 3.10", W("Malachie", lt(19)),
       "« Apportez à la maison du trésor toutes les dîmes, afin qu'il y ait de la nourriture dans ma maison ; " + m(0, "mettez-moi de la sorte à l'épreuve") + ", dit l'Éternel des armées. »",
       lt(20), lt(21) - 0.2, [W("mettez", lt(20))], size=44, ref_label="MALACHIE 3.10")

S = nxt(lt(21))
title(S, ["Lire avec [soin]"], lt(21) + 0.1, "Un verset souvent cité", hl=W("soin", lt(21)), size=96)
tg(S, 450, "Un peuple tombé dans l'indifférence", W("indifférence", lt(21)), "acc", 28)
stk(S, "baton-lit-livre", 1100, 250, 400, lt(21) + 0.7)

S = nxt(lt(22))
title(S, ["Pas une formule", "[magique]"], lt(22) + 0.1, "Attention", hl=W("magique", lt(22)), size=84)
tg(S, 450, "Aucune promesse de richesse", W("riche", lt(22)), "", 32)
tg(S, 540, "Dieu ne s'engage pas à rendre plus", W("engage", lt(22)), "acc", 28)
stk(S, "baton-refuse-promesse-miracle", 1050, 250, 480, lt(22) + 0.7)

S = nxt(lt(23))
title(S, ["Obtenir", "ou [adorer] ?"], lt(23) + 0.1, "Deux façons de donner", hl=W("adoration", lt(23)), size=88)
tg(S, 450, "Pour obtenir : du marchandage", W("marchandage", lt(23)), "", 30)
tg(S, 540, "Par confiance : de l'adoration", W("adoration", lt(23)), "acc", 30)
stk(S, "balance-juste-coche", 1100, 260, 440, lt(23) + 0.7)

S = nxt(lt(24))
title(S, ["Ouvrir la main", "avec [confiance]"], lt(24) + 0.1, "Une différence énorme", hl=W("confiance", lt(24)), size=84)
tg(S, 450, "Pas un retour garanti", W("garanti", lt(24)), "acc", 36)
stk(S, "main-ouverte-confiance", 1100, 300, 420, lt(24) + 0.7)

S = nxt(lt(25))
title(S, ["La confiance,", "pas la [peur]"], lt(25) + 0.1, "Retiens ceci", hl=W("peur", lt(25)), size=88)
stk(S, "baton-serein", 1150, 230, 300, lt(25) + 0.7)

S = nxt(lt(26))
title(S, ["Ne te [condamne] pas"], lt(26) + 0.1, "Si tu as donné pour recevoir", hl=W("condamne", lt(26)), size=88)
tg(S, 450, "Recentre ton cœur", W("recentre", lt(26)), "", 34)
tg(S, 540, "Sur la confiance, pas sur le résultat", W("résultat", lt(26)), "acc", 28)
stk(S, "baton-pose-fardeau", 1100, 250, 400, lt(26) + 0.7)

S = nxt(lt(27))
title(S, ["Si cette vidéo", "t'[aide]…"], lt(27) + 0.1, "Un instant", hl=W("aide", lt(27)))
tg(S, 450, "Abonne-toi", W("abonne", lt(27)) + 0.2, "acc", 72)
tg(S, 600, "Chaque semaine, un principe biblique simple", W("semaine", lt(28)) + 0.2, "", 34)
stk(S, "croix-verte", 1200, 280, 260, lt(27) + 0.8, rot=-3)
stk(S, "baton-lit-livre", 1520, 300, 300, lt(27) + 1.2, rot=2)
bw("Abonne-toi", W("abonne", lt(27)) + 0.4, 1.0)

# ================================================================ 04 · Passage 3 : Marc 12.41-44
S = nxt(lt(29))
title(S, ["Passage 3 :", "la [veuve]"], lt(29) + 0.1, "Évangile de Marc", hl=W("Marc", lt(29)), size=88)
tg(S, 450, "Marc 12.41-44", W("quarante", lt(29)), "acc", 38)
stk(S, "livre-croix-ouvert", 1100, 250, 420, lt(29) + 0.7, rot=-3)

S = nxt(lt(30))
title(S, ["Deux petites", "[pièces]"], lt(30) + 0.1, "Au temple", hl=W("pièces", lt(30)), size=92)
tg(S, 450, "Des riches donnent beaucoup", W("riches", lt(30)), "", 32)
tg(S, 540, "Une pauvre veuve donne deux pièces", W("veuve", lt(30)), "acc", 28)
stk(S, "veuve-deux-pieces", 1100, 200, 380, lt(30) + 0.7)

parole(lt(31) - 0.1, "Marc 12.43", lt(31) + 0.2,
       "« Cette pauvre veuve " + m(0, "a mis plus") + " qu'aucun de ceux qui ont mis dans le tronc. »",
       lt(31) + 0.3, lt(32) - 0.2, [W("plus", lt(31))], size=56, ref_label="MARC 12.43")

S = nxt(lt(32))
title(S, ["Il regarde", "le [cœur]"], lt(32) + 0.1, "Jésus", hl=W("cœur", lt(32)), size=92)
tg(S, 450, "Pas seulement le montant", W("montant", lt(32)), "acc", 34)
stk(S, "baton-regard-respectueux", 1100, 250, 380, lt(32) + 0.7)

S = nxt(lt(33))
title(S, ["Un geste [libre]"], lt(33) + 0.1, "Mais attention", hl=W("libre", lt(33)), size=96)
tg(S, 450, "Il félicite, il n'impose rien", W("impose", lt(33)), "", 32)
tg(S, 540, "Ta famille compte aussi", W("famille", lt(33)), "acc", 34)
stk(S, "balance-travail-famille", 1100, 260, 440, lt(33) + 0.7)

S = nxt(lt(34))
title(S, ["Pas mesurée", "par le [chiffre]"], lt(34) + 0.1, "Ta générosité", hl=W("chiffre", lt(34)), size=84)
tg(S, 450, "Une pression en moins", W("pression", lt(34)), "acc", 36)
stk(S, "baton-pose-fardeau", 1100, 250, 400, lt(34) + 0.7)

S = nxt(lt(35))
title(S, ["Deux [pièces],", "un geste sincère"], lt(35) + 0.1, "Pourquoi Jésus s'arrête", hl=W("pièces", lt(35)), size=80)
tg(S, 450, "La confiance et la sincérité", W("sincérité", lt(35)), "acc", 32)
stk(S, "veuve-deux-pieces", 1100, 200, 380, lt(35) + 0.7)

# ================================================================ 05 · Passage 4 : 2 Corinthiens 8.12
parole(lt(36), "2 Corinthiens 8.12", W("Corinthiens", lt(36)),
       "« Car, si l'on est animé d'un bon vouloir, on est bien accueilli " + m(0, "selon ce que l'on a") + ", et non selon ce que l'on n'a pas. »",
       lt(37), lt(38) - 0.2, [W("accueilli", lt(37))], size=48, ref_label="2 CORINTHIENS 8.12")

S = nxt(lt(38))
title(S, ["Le verset le plus", "[libérateur]"], lt(38) + 0.1, "Pour qui est en difficulté", hl=W("libérateur", lt(38)), size=80)
stk(S, "baton-delivre-culpabilite", 1100, 200, 340, lt(38) + 0.7)

S = nxt(lt(39))
title(S, ["Dieu regarde", "ce que tu [as]"], lt(39) + 0.1, "Pas ce que tu n'as pas", hl=W("regarde", lt(39)), size=84)
tg(S, 450, "Et la disposition de ton cœur", W("disposition", lt(39)), "acc", 32)
stk(S, "main-ouverte-confiance", 1100, 300, 420, lt(39) + 0.7)

S = nxt(lt(40))
title(S, ["Pas comme celui", "qui gagne [plus]"], lt(40) + 0.1, "Cela change tout", hl=W("plus", lt(40)), size=80)
tg(S, 450, "Donne à ta mesure", lt(40) + 3.0, "acc", 36)
stk(S, "baton-compare-maison", 1050, 260, 560, lt(40) + 0.7)

S = nxt(lt(41))
title(S, ["La phrase qui enlève", "la [culpabilité]"], lt(41) + 0.1, "Retiens-la", hl=W("culpabilité", lt(41)), size=72)
tg(S, 450, "Dieu m'accueille selon ce que j'ai", W("accueille", lt(41)), "acc", 30)
tg(S, 540, "Pas selon ce que je n'ai pas", W("n'ai", lt(41)) if False else lt(41) + 5.0, "", 30)
stk(S, "baton-delivre-culpabilite", 1100, 200, 340, lt(41) + 0.7)

S = nxt(lt(42))
title(S, ["Répète-la,", "à voix [haute]"], lt(42) + 0.1, "Si besoin", hl=W("haute", lt(42)), size=88)
tg(S, 450, "Chaque fois que la culpabilité revient", W("revient", lt(42)), "acc", 28)
stk(S, "baton-priere", 1150, 230, 300, lt(42) + 0.7)

# ================================================================ 06 · Passage 5 : Proverbes 3.9
parole(lt(43), "Proverbes 3.9", W("Proverbes", lt(43)),
       "« Honore l'Éternel avec tes biens, et avec " + m(0, "les prémices de tout ton revenu") + ". »",
       lt(44), lt(45) - 0.2, [W("prémices", lt(44))], size=56, ref_label="PROVERBES 3.9")

S = nxt(lt(45))
title(S, ["Les [prémices] :", "la première part"], lt(45) + 0.1, "Ce que ça veut dire", hl=W("prémices", lt(45)), size=80)
tg(S, 450, "Pas ce qui reste à la fin du mois", W("reste", lt(45)), "acc", 30)
stk(S, "enveloppe-premiere-part", 1100, 280, 440, lt(45) + 0.7)

S = nxt(lt(46))
title(S, ["Je donnerai quand", "j'[aurai]…"], lt(46) + 0.1, "On se dit", hl=W("aurai", lt(46)), size=84)
tg(S, 450, "Le plus souvent, il ne reste rien", W("rien", lt(46)), "acc", 32)
stk(S, "baton-soucieux", 1150, 230, 300, lt(46) + 0.7)

S = nxt(lt(47))
title(S, ["[Décider]", "d'avance"], lt(47) + 0.1, "Même une toute petite part", hl=W("décider", lt(47)), size=96)
tg(S, 450, "Ça change ta manière de vivre ton argent", W("manière", lt(47)), "acc", 28)
stk(S, "baton-choisit-un-geste", 1100, 250, 400, lt(47) + 0.7)

S = nxt(lt(48))
title(S, ["De la survie", "à la [confiance]"], lt(48) + 0.1, "Un changement", hl=W("confiance", lt(48)), size=84)
tg(S, 450, "Une part a déjà une destination", W("destination", lt(48)), "acc", 30)
stk(S, "camembert-petite-part", 1100, 260, 400, lt(48) + 0.7)

S = nxt(lt(49))
title(S, ["Garder tes", "[besoins] essentiels"], lt(49) + 0.1, "Sans les négliger", hl=W("besoins", lt(49)), size=80)
tg(S, 450, "Prendre soin des siens", W("siens", lt(49)), "acc", 36)
stk(S, "cartes-besoins-essentiels", 1050, 300, 560, lt(49) + 0.7)

S = nxt(lt(50))
title(S, ["Les deux vont", "[ensemble]"], lt(50) + 0.1, "L'équilibre", hl=W("ensemble", lt(50)), size=88)
tg(S, 450, "Prendre soin de ta famille", W("famille", lt(50)), "", 34)
tg(S, 540, "Honorer Dieu avec une part", W("honorer", lt(50)), "acc", 32)
stk(S, "balance-travail-famille", 1100, 260, 440, lt(50) + 0.7)

# ================================================================ 07 · Les cinq étapes
S = nxt(lt(51))
title(S, ["Passons à la", "[pratique]"], lt(51) + 0.1, "Cinq étapes", hl=W("pratique", lt(51)), size=92)
tg(S, 450, "Quand les finances sont serrées", W("serrées", lt(51)), "acc", 32)
stk(S, "liste-cinq-etapes", 1100, 240, 380, lt(51) + 0.7, rot=-1)

S = nxt(lt(52))
title(S, ["Étape 1 :", "ta [conviction]"], lt(52) + 0.1, "Sans culpabilité", hl=W("conviction", lt(52)), size=88)
tg(S, 450, "Avec calme", W("calme", lt(52)), "acc", 40)
stk(S, "baton-lit-livre", 1100, 250, 400, lt(52) + 0.7)

S = nxt(lt(53))
title(S, ["Étape 2 :", "les [besoins] d'abord"], lt(53) + 0.1, "Ce n'est pas un manque de foi", hl=W("besoins", lt(53)), size=76)
tg(S, 420, "Logement, nourriture", W("nourriture", lt(53)), "", 32)
tg(S, 500, "Santé, transports pour travailler", W("transports", lt(53)), "", 30)
tg(S, 580, "De la responsabilité", W("responsabilité", lt(53)), "acc", 34)
stk(S, "cartes-besoins-essentiels", 1050, 300, 560, lt(53) + 0.7)

S = nxt(lt(54))
title(S, ["Écris-les,", "avec leur [montant]"], lt(54) + 0.1, "Pour savoir", hl=W("montant", lt(54)), size=80)
tg(S, 450, "Ce qu'il te reste ensuite", W("reste", lt(54)), "acc", 34)
stk(S, "baton-ecrit-liste", 1100, 250, 400, lt(54) + 0.7)

S = nxt(lt(55))
title(S, ["Étape 3 :", "une [part]"], lt(55) + 0.1, "En proportion", hl=W("part", lt(55)), size=92)
tg(S, 420, "Pas la part des autres : la tienne", W("tienne", lt(55)), "", 28)
tg(S, 500, "Décider à l'avance", W("avance", lt(55)), "", 34)
tg(S, 580, "Avec ton conjoint", W("conjoint", lt(55)), "acc", 34)
stk(S, "camembert-petite-part", 1100, 260, 400, lt(55) + 0.7)

S = nxt(lt(56))
title(S, ["Plus petit,", "pas un [échec]"], lt(56) + 0.1, "Si c'est trop lourd", hl=W("échec", lt(56)), size=88)
tg(S, 450, "Un point de départ", W("départ", lt(56)), "acc", 36)
stk(S, "baton-patient-calme", 1100, 260, 380, lt(56) + 0.7)

S = nxt(lt(57))
title(S, ["Un [pourcentage],", "pas un montant"], lt(57) + 0.1, "Si ton revenu change", hl=W("pourcentage", lt(57)), size=80)
tg(S, 450, "Il s'ajuste tout seul", W("ajuste", lt(57)), "acc", 36)
stk(S, "baton-budget", 1100, 250, 440, lt(57) + 0.7)

S = nxt(lt(58))
title(S, ["Étape 4 :", "en [premier]"], lt(58) + 0.1, "Donne régulièrement", hl=W("premier", lt(58)), size=92)
tg(S, 450, "Un virement le jour de la paie", W("virement", lt(58)), "", 32)
tg(S, 540, "Ou une enveloppe", W("enveloppe", lt(58)), "acc", 36)
stk(S, "enveloppe-premiere-part", 1100, 280, 440, lt(58) + 0.7)

S = nxt(lt(59))
title(S, ["Étape 5 :", "[augmente] peu à peu"], lt(59) + 0.1, "Quand ta situation s'améliore", hl=W("augmente", lt(59)), size=76)
tg(S, 450, "Un petit pas à la fois", W("petit", lt(59)), "acc", 36)
stk(S, "escalier-trois-marches", 1100, 250, 440, lt(59) + 0.7)

S = nxt(lt(60))
title(S, ["Des occasions", "[naturelles]"], lt(60) + 0.1, "Relever ta part, avec joie", hl=W("naturelles", lt(60)), size=84)
tg(S, 420, "Une augmentation, une prime", W("prime", lt(60)), "", 32)
tg(S, 500, "Une dette terminée", W("terminée", lt(60)), "acc", 34)
stk(S, "escalier-revenu-progres", 1100, 250, 440, lt(60) + 0.7)

S = nxt(lt(61))
title(S, ["Donner", "[autrement]"], lt(61) + 0.1, "Quand c'est trop serré", hl=W("autrement", lt(61)), size=92)
tg(S, 420, "Du temps, un service", W("service", lt(61)), "", 34)
tg(S, 500, "Un repas, ta présence", W("présence", lt(61)), "acc", 34)
stk(S, "baton-offre-temps", 1100, 250, 400, lt(61) + 0.7)

S = nxt(lt(62))
title(S, ["De vrais [dons]"], lt(62) + 0.1, "Ils comptent aussi", hl=W("dons", lt(62)), size=96)
tg(S, 450, "Aider une famille voisine", W("voisine", lt(62)), "", 34)
tg(S, 540, "Rendre service à l'église", W("service", lt(62)), "acc", 32)
stk(S, "baton-repas-voisin", 1050, 250, 500, lt(62) + 0.7)

# ================================================================ 08 · Les pièges
S = nxt(lt(63))
title(S, ["Cinq [pièges]", "à éviter"], lt(63) + 0.1, "Attention", hl=W("pièges", lt(63)), size=88)
tg(S, 450, "1 · Donner sous la culpabilité", W("culpabilité", lt(63)), "", 30)
tg(S, 540, "Dieu aime celui qui donne avec joie", W("joie", lt(63)), "acc", 28)
stk(S, "drapeau-rouge", 1150, 270, 300, lt(63) + 0.7)

S = nxt(lt(64))
title(S, ["Piège 2 :", "le [loyer]"], lt(64) + 0.1, "Donner l'essentiel", hl=W("loyer", lt(64)), size=92)
tg(S, 450, "Te retrouver à découvert", W("découvert", lt(64)), "acc", 34)
stk(S, "decouvert-rouge", 1100, 250, 440, lt(64) + 0.7)

S = nxt(lt(65))
title(S, ["Dette, retour,", "[comparaison]"], lt(65) + 0.1, "Pièges 3, 4 et 5", hl=W("comparer", lt(65)), size=84)
tg(S, 420, "3 · T'endetter pour donner", W("endetter", lt(65)), "", 30)
tg(S, 500, "4 · Donner pour recevoir", W("recevoir", lt(65)), "", 30)
tg(S, 580, "5 · Te comparer aux autres", W("comparer", lt(65)), "acc", 30)
stk(S, "carte-chaine", 1100, 250, 440, lt(65) + 0.7)

S = nxt(lt(66))
title(S, ["Ton propre", "[point de départ]"], lt(66) + 0.1, "Ta fidélité", hl=W("fidélité", lt(66)), size=80)
tg(S, 450, "Chacun a sa situation", W("situation", lt(66)), "acc", 34)
stk(S, "baton-content-simple", 1100, 250, 400, lt(66) + 0.7)

S = nxt(lt(67))
title(S, ["Un responsable", "te met la [pression]"], lt(67) + 0.1, "Que faire ?", hl=W("pression", lt(67)), size=76)
tg(S, 450, "Parle-lui calmement", W("calmement", lt(67)), "", 34)
tg(S, 540, "Ou demande l'avis d'un croyant mûr", W("mûr", lt(67)), "acc", 28)
stk(S, "baton-ecoute-conseiller", 1100, 250, 440, lt(67) + 0.7)

S = nxt(lt(68))
title(S, ["Un bon responsable", "est [bienveillant]"], lt(68) + 0.1, "Il accueille", hl=W("bienveillance", lt(68)), size=72)
tg(S, 450, "Pas de honte pour ton budget", W("honte", lt(68)), "acc", 32)
stk(S, "couple-conseiller-table", 1050, 250, 560, lt(68) + 0.7)

# ================================================================ 09 · Exemple
S = nxt(lt(69))
title(S, ["Un exemple :", "Sandra et [Marc]"], lt(69) + 0.1, "Prenons", hl=W("Marc", lt(70)), size=84)
tg(S, 450, "Un petit salaire, une dette", W("dette", lt(70)), "", 32)
tg(S, 540, "Coupables de ne pas donner", W("coupables", lt(70)), "acc", 32)
stk(S, "couple-fin-mois-table", 1050, 250, 540, lt(69) + 0.8)

S = nxt(lt(71))
title(S, ["Un soir :", "[prier] et écrire"], lt(71) + 0.1, "Ils s'assoient", hl=W("prient", lt(71)), size=84)
tg(S, 450, "Leur budget, écrit", W("budget", lt(71)), "", 34)
tg(S, 540, "Les besoins d'abord", W("besoins", lt(71)), "acc", 34)
stk(S, "couple-prie-ensemble", 1050, 250, 520, lt(71) + 0.7)

S = nxt(lt(72))
title(S, ["Une petite part,", "avec [paix]"], lt(72) + 0.1, "Leur décision", hl=W("paix", lt(72)), size=84)
tg(S, 450, "Un virement le jour de la paie", W("virement", lt(72)), "acc", 32)
stk(S, "couple-enveloppe-table", 1050, 250, 560, lt(72) + 0.7)

S = nxt(lt(73))
title(S, ["Quelques mois", "[plus tard]"], lt(73) + 0.1, "Les premiers effets", hl=W("tard", lt(73)), size=88)
tg(S, 420, "Des dépenses réduites", W("réduit", lt(73)), "", 32)
tg(S, 500, "Leur part augmente", W("augmentent", lt(73)), "", 32)
tg(S, 580, "La dette continue d'être remboursée", W("rembourser", lt(73)), "acc", 28)
stk(S, "couple-petit-credit-presque-fini", 1050, 260, 480, lt(73) + 0.7)

S = nxt(lt(74))
title(S, ["Retrouver la [paix]"], lt(74) + 0.1, "Pas de promesse de richesse", hl=W("paix", lt(74)), size=92)
tg(S, 450, "La joie de donner librement", W("librement", lt(74)), "acc", 32)
stk(S, "couple-heureux", 1050, 250, 520, lt(74) + 0.7)

S = nxt(lt(75))
title(S, ["Parler au", "[pasteur]"], lt(75) + 0.1, "Un soutien", hl=W("pasteur", lt(75)), size=92)
tg(S, 450, "Il les encourage", W("encourage", lt(75)), "", 34)
tg(S, 540, "À leur rythme", W("rythme", lt(75)), "acc", 36)
stk(S, "couple-conseiller-table", 1050, 250, 560, lt(75) + 0.7)

S = nxt(lt(76))
title(S, ["Un [exemple],", "pas un témoignage"], lt(76) + 0.1, "À retenir", hl=W("exemple", lt(76)), size=78)
tg(S, 450, "Aucune méthode ne garantit un résultat", W("garantit", lt(76)), "acc", 30)
stk(S, "colombe", 1100, 280, 300, lt(76) + 0.7, rot=3)

S = nxt(lt(77))
title(S, ["Le principe reste :", "donner avec [paix]"], lt(77) + 0.1, "Mais", hl=W("paix", lt(77)), size=72)
tg(S, 450, "Avec ce que l'on a", lt(77) + 3.0, "", 34)
tg(S, 540, "Sans pression", W("pression", lt(77)), "acc", 36)
stk(S, "baton-serein", 1150, 230, 300, lt(77) + 0.7)

# ================================================================ 10 · Récapitulatif et action
S = nxt(lt(78))
title(S, ["L'[essentiel]"], lt(78) + 0.1, "Retenons", hl=lt(78) + 0.4, size=96)
stk(S, "livre-croix-ouvert", 1050, 300, 420, lt(78) + 0.5, rot=-3)

S = nxt(lt(79))
title(S, ["À [retenir]"], lt(79) + 0.1, "Le fond", hl=lt(79) + 0.6, size=96)
tg(S, 420, "Tout vient de Dieu", W("vient", lt(79)), "", 32)
tg(S, 500, "La confiance, pas la peur", W("confiance", lt(79)), "", 32)
tg(S, 580, "Le cœur et ce que tu as", W("regarde", lt(79)), "", 32)
tg(S, 660, "Donner en premier", W("premier", lt(79)), "acc", 32)
stk(S, "liste-cinq-etapes", 1250, 260, 400, lt(79) + 0.7, rot=-1)

S = nxt(lt(80))
title(S, ["La [reconnaissance],", "pas la culpabilité"], lt(80) + 0.1, "Le bon moteur", hl=W("reconnaissance", lt(80)), size=76)
stk(S, "baton-gratitude-carnet", 1100, 250, 400, lt(80) + 0.7)

S = nxt(lt(81))
title(S, ["Cinq [étapes]"], lt(81) + 0.1, "Rappel", hl=lt(81) + 0.6, size=96)
tg(S, 420, "1 · Ta conviction", W("clarifier", lt(81)), "", 30)
tg(S, 500, "2 · Les besoins essentiels", W("couvrir", lt(81)), "", 30)
tg(S, 580, "3 · Une part en proportion", W("choisir", lt(81)), "", 30)
tg(S, 660, "4 · Régulier, et en premier", W("régulièrement", lt(81)), "", 30)
tg(S, 740, "5 · Augmenter peu à peu", W("augmenter", lt(81)), "acc", 30)
stk(S, "liste-cinq-etapes", 1250, 260, 400, lt(81) + 0.7, rot=-1)

S = nxt(lt(82))
title(S, ["Cette semaine :", "ta [part]"], lt(82) + 0.1, "Ton action", hl=W("pourcentage", lt(82)), size=88)
tg(S, 450, "Écris ton pourcentage", W("pourcentage", lt(82)), "", 34)
tg(S, 540, "Programme ton premier don", W("programme", lt(82)), "acc", 32)
stk(S, "baton-ecrit-liste", 1100, 250, 400, lt(82) + 0.7)

S = nxt(lt(83))
title(S, ["Foi, sagesse", "et [joie]"], lt(83) + 0.1, "Donner", hl=W("joie", lt(83)), size=92)
tg(S, 450, "Pas comme les autres", W("autres", lt(83)), "acc", 34)
stk(S, "baton-content", 1150, 230, 300, lt(83) + 0.7)

S = nxt(lt(84))
title(S, ["Quel est ton plus", "grand [frein] ?"], lt(84) + 0.1, "Et toi", hl=W("frein", lt(84)), size=76)
stk(S, "baton-pense", 1150, 230, 260, lt(84) + 0.7)
cta = put(S, 80, 470, '<svg viewBox="0 0 120 100"><path d="M10 12 h100 a8 8 0 0 1 8 8 v46 a8 8 0 0 1 -8 8 h-58 l-22 20 v-20 h-20 a8 8 0 0 1 -8 -8 v-46 a8 8 0 0 1 8 -8 z"/></svg>Réponds en commentaire', "cta")
blur_in(cta, W("commentaire", lt(85)) - 0.6, 14)
sfx("click", W("commentaire", lt(85)) - 0.6, 0.8)
tg(S, 620, "Abonne-toi", W("abonne", lt(86)), "acc", 56)

cam(VOICE_END + 0.2, "all")

# ================================================================ assemble
build(
    chapters=[("01", "Introduction", 0, lt(9)), ("02", "Passages 1 et 2", lt(9), lt(29)), ("03", "Passages 3 à 5", lt(29), lt(51)),
              ("04", "Étapes et pièges", lt(51), lt(69)), ("05", "Exemple", lt(69), lt(78)), ("06", "À retenir", lt(78), DUR)],
    suppress=SUP + [(VOICE_END + 0.3, DUR)],
    endcard={"kicker": "Abonne-toi", "title": "Foi et [Finances]", "button": "S'abonner",
             "stickers": [("livre-croix-ferme", 140, 620, 320, -6), ("baton-priere", 1560, 560, 240, 4)]},
    endcard_t=VOICE_END + 0.8,
)
