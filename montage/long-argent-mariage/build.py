"""Vidéo longue « Comment gérer l'argent dans le mariage selon la Bible » — style 02 en 16:9, ~10 min.
5 passages (séquence « Parole » identique), appel à s'abonner au milieu, réunion de 20 minutes, 5 idées fausses, exemple (Julien et Amandine), récapitulatif.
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

THEME = {"brand": "Foi et Finances", "title": "Foi et Finances - L'argent dans le mariage selon la Bible", "lang": "fr"}
COLS, ROWS = 10, 9
VOICE_END = 588.8
s.setup(here=HERE, duration=604.1, cols=COLS, rows=ROWS, fmt="16:9", theme=THEME)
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
    raise KeyError((prefix, after))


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
title(S, ["L'argent", "à [deux]"], 0.1, "Une source de tension fréquente", hl=W("couple", 0.0), size=100)
tg(S, 450, "Souvent, pas le montant", W("montant", 0.0), "", 38)
tg(S, 540, "Mais la façon d'en parler", W("façon", 0.0), "acc", 38)
tg(S, 630, "Cinq principes de la Bible", W("principes", 6.5), "", 38)
stk(S, "couple-table-cafe-comptes", 1050, 220, 560, 0.6)

S = nxt(11.9)
title(S, ["Pas pour désigner", "un [coupable]"], 12.0, "Une chose très importante", hl=W("coupable", 11.9), size=84)
tg(S, 450, "Aucun principe n'est une baguette magique", W("baguette", 11.9), "", 32)
tg(S, 540, "Aucun ne remplace un professionnel", W("professionnel", 11.9), "acc", 32)
stk(S, "baton-serein", 1100, 260, 300, 12.6)

S = nxt(23.0)
title(S, ["Quatre [repères]", "solides"], 23.1, "Pas de tableur dans la Bible", hl=W("repères", 23.0), size=90)
tg(S, 440, "L'unité", W("unité", 23.0), "", 38)
tg(S, 520, "La vérité", W("vérité", 23.0), "", 38)
tg(S, 600, "La planification", W("planification", 23.0), "", 38)
tg(S, 680, "Le service", W("service", 23.0), "acc", 38)
stk(S, "boussole", 1100, 240, 420, 23.7)

S = nxt(34.0)
title(S, ["Au [programme]"], 34.1, "Dans cette vidéo", hl=34.7)
tg(S, 420, "5 passages", W("cinq", 34.0, 0), "", 40)
tg(S, 500, "5 principes pour ton couple", W("cinq", 34.0, 1), "", 40)
tg(S, 580, "Une réunion de 20 minutes", W("vingt", 34.0), "", 40)
tg(S, 660, "5 idées fausses", W("cinq", 34.0, 2), "", 40)
tg(S, 740, "Un exemple", W("exemple", 34.0), "acc", 40)
stk(S, "liste-cinq-etapes", 1100, 240, 380, 34.7, rot=-1)

S = nxt(43.6)
title(S, ["Reste jusqu'à", "[la fin]"], 43.7, "Deux promesses", hl=W("fin", 43.6), size=96)
tg(S, 450, "Le 5e principe : le plus oublié", W("oublie", 43.6), "", 34)
tg(S, 540, "Une réunion à tenir cette semaine", W("réunion", 43.6), "acc", 34)
stk(S, "horloge-vingt-minutes", 1100, 240, 460, 44.3)

S = nxt(50.3)
title(S, ["Pas un conseil", "[personnalisé]"], 50.4, "Une précision importante", hl=W("personnalisé", 50.3), size=78)
tg(S, 450, "Une réflexion biblique générale", W("réflexion", 50.3), "", 36)
tg(S, 540, "À adapter à ta situation", W("adaptes", 50.3), "acc", 38)
stk(S, "baton-pense", 1150, 230, 270, 51.0)
hit(W("personnalisé", 50.3), 0.8)

# ================================================================ 02 · Principe 1 : parler d'argent
S = nxt(60.2)
title(S, ["Principe 1 :", "[parler] d'argent"], 60.3, "Premier principe", hl=W("parler", 60.2), size=90)
tg(S, 450, "Pas seulement en cas de problème", W("problème", 60.2), "", 34)
tg(S, 540, "Régulièrement, calmement", W("calmement", 60.2), "acc", 36)
stk(S, "couple-aveu-doux", 1050, 250, 540, 60.9)

parole(68.4, "Amos 3.3", W("Amos", 68.4),
       f"« {m(0, 'Deux hommes marchent-ils ensemble')}, sans en être convenus ? »",
       71.9, 75.3, [W("ensemble", 71.8)], size=56)

S = nxt(75.8)
title(S, ["Se mettre d'accord", "sur la [direction]"], 75.9, "Le bon sens d'Amos", hl=W("direction", 75.8), size=80)
tg(S, 450, "Revenus, dettes, objectifs", W("dettes", 75.8), "", 34)
tg(S, 540, "Sinon : chacun de son côté", W("chacune", 75.8), "acc", 34)
stk(S, "couple-marche-ensemble", 1050, 250, 580, 76.5)

S = nxt(89.8)
title(S, ["Le silence", "[fragilise]"], 89.9, "On évite le sujet", hl=W("fragilise", 89.8), size=96)
tg(S, 450, "Alors on se tait", W("tait", 89.8), "", 36)
tg(S, 540, "Les non-dits s'accumulent", W("non-dits", 89.8), "acc", 36)
stk(S, "baton-nuage-inquiet", 1150, 200, 270, 90.5)

S = nxt(99.6)
title(S, ["Le signe qui", "[ne trompe pas]"], 99.7, "Tu te reconnais ?", hl=W("trompe", 99.6), size=84)
tg(S, 440, "Tu ignores les revenus de l'autre", W("gagne", 99.6), "", 32)
tg(S, 520, "Ou le total de vos dettes", W("devez", 99.6), "", 32)
tg(S, 600, "Tu n'en parles que fâché", W("fâché", 99.6), "acc", 34)
stk(S, "drapeau-rouge", 1150, 270, 300, 100.3)

S = nxt(107.5)
title(S, ["Un [rendez-vous]", "régulier"], 107.6, "Ce que tu peux changer", hl=W("rendez-vous", 107.5), size=88)
tg(S, 440, "À heure fixe", W("heure", 107.5), "", 36)
tg(S, 520, "Hors des moments de tension", W("tension", 107.5), "acc", 34)
stk(S, "calendrier-mois", 1100, 260, 440, 108.2)

# ================================================================ 03 · Principe 2 : une seule équipe
S = nxt(115.6)
title(S, ["Principe 2 :", "une seule [équipe]"], 115.7, "Deuxième principe", hl=W("équipe", 115.6), size=84)
tg(S, 450, "Pas deux joueurs qui comptent leurs points", W("joueurs", 115.6), "", 30)
tg(S, 540, "Les mêmes objectifs", W("objectifs", 115.6), "acc", 36)
stk(S, "couple-equipe-drapeau", 1100, 250, 460, 116.3)

parole(123.4, "Genèse 2.24", W("Genèse", 123.4),
       f"« C'est pourquoi l'homme quittera son père et sa mère, et s'attachera à sa femme, et ils deviendront {m(0, 'une seule chair')}. »",
       126.2, 131.8, [W("seule", 126.0)], size=48)

S = nxt(132.3)
title(S, ["Une [union],", "pas une colocation"], 132.4, "Ce que dit le verset", hl=W("union", 132.3), size=84)
tg(S, 450, "Pas un règlement de comptes", W("règlement", 132.3), "", 34)
tg(S, 540, "Dans un couple : pas de concurrence", W("concurrence", 132.3), "acc", 32)
stk(S, "couple-heureux", 1050, 250, 520, 133.0)

S = nxt(142.4)
title(S, ["Quelle [formule] ?"], 142.5, "Compte commun ou séparés", hl=W("pratique", 142.4) + 0.4, size=96)
tg(S, 440, "Un compte commun", W("commun", 142.4, 0), "", 36)
tg(S, 520, "Des comptes séparés + une part commune", W("séparés", 142.4), "", 30)
tg(S, 600, "La Bible ne tranche pas", W("tranche", 142.4), "acc", 36)
stk(S, "couple-epargne", 1100, 250, 460, 143.1)

S = nxt(154.3)
title(S, ["« Mon » argent,", "« [ton] » argent"], 154.4, "Le signe", hl=W("ton", 154.3), size=84)
tg(S, 450, "Plutôt que « notre budget »", W("notre", 154.3), "", 34)
tg(S, 540, "Seul à décider : « c'est moi qui gagne »", W("gagne", 154.3), "acc", 30)
stk(S, "baton-decide-seul", 1100, 250, 360, 155.0)

S = nxt(164.4)
title(S, ["Vos [règles]", "de base"], 164.5, "Ce que tu peux changer", hl=W("règles", 164.4), size=96)
tg(S, 430, "Qui paie quoi", W("paie", 164.4), "", 34)
tg(S, 510, "Quelle part est commune", W("commune", 164.4), "", 34)
tg(S, 590, "Une somme perso, sans rendre compte", W("librement", 164.4), "acc", 32)
stk(S, "enveloppes-budget", 1100, 260, 380, 165.1, rot=-2)

S = nxt(176.2)
title(S, ["Si cette vidéo", "t'[aide]…"], 176.3, "Un instant", hl=W("aide", 176.2))
tg(S, 450, "Abonne-toi", W("abonne", 176.2) + 0.2, "acc", 72)
tg(S, 600, "Chaque semaine, un principe biblique simple", W("chaque", 180.0) + 0.2, "", 34)
stk(S, "croix-verte", 1200, 280, 260, 177.0, rot=-3)
stk(S, "baton-lit-livre", 1520, 300, 300, 177.4, rot=2)
bw("Abonne-toi", W("abonne", 176.2) + 0.4, 1.0)

# ================================================================ 04 · Principe 3 : planifier ensemble
S = nxt(185.5)
title(S, ["Principe 3 :", "planifier à [deux]"], 185.6, "Troisième principe", hl=W("planifier", 185.5), size=84)
tg(S, 450, "Un budget fait à deux", W("deux", 186.0), "", 36)
tg(S, 540, "Pas imposé par un seul", W("imposé", 185.5), "acc", 36)
stk(S, "couple-tour-calcul", 1050, 250, 500, 186.2)

parole(191.5, "Luc 14.28", W("Luc", 191.5),
       f"« Car, lequel de vous, s'il veut bâtir une tour, ne s'assied d'abord pour {m(0, 'calculer la dépense')} et voir s'il a de quoi la terminer ? »",
       194.4, 199.8, [W("calculer", 194.3)], size=48)

S = nxt(200.2)
title(S, ["Calculer", "[ensemble]"], 200.3, "Ce que change le couple", hl=W("ensemble", 200.2), size=100)
tg(S, 450, "Chacun voit la même réalité", W("réalité", 200.2), "", 34)
tg(S, 540, "Pas de dépense surprise", W("surpris", 200.2), "acc", 36)
stk(S, "couple-budget", 1050, 250, 520, 200.9)

S = nxt(212.3)
title(S, ["Un budget n'est pas", "un [contrôle]"], 212.4, "Ses vraies priorités", hl=W("contrôler", 212.3), size=80)
tg(S, 430, "Loyer, courses, dettes", W("loyer", 212.3), "", 34)
tg(S, 510, "Épargne, générosité", W("épargne", 212.3), "", 34)
tg(S, 590, "Et un peu de plaisir", W("plaisir", 212.3), "acc", 34)
stk(S, "tuiles-essentiel", 1100, 250, 440, 213.0)

S = nxt(223.5)
title(S, ["Un seul [gère],", "l'autre subit"], 223.6, "Le signe", hl=W("gère", 223.5), size=84)
tg(S, 450, "Comptes découverts en fin de mois", W("fin", 223.5), "", 32)
tg(S, 540, "Avec le même soupir", W("soupir", 223.5), "acc", 36)
stk(S, "drapeau-rouge", 1150, 270, 300, 224.2)

S = nxt(231.4)
title(S, ["Trois [priorités],", "pas dix"], 231.5, "Ce que tu peux changer", hl=W("priorités", 231.4), size=88)
tg(S, 440, "Vos revenus et dépenses fixes", W("fixes", 231.4), "", 32)
tg(S, 520, "Trois priorités ensemble", W("trois", 231.4), "acc", 36)
stk(S, "escalier-trois-marches", 1100, 260, 420, 232.1)

# ================================================================ 05 · Principe 4 : dire la vérité
S = nxt(240.7)
title(S, ["Principe 4 :", "dire la [vérité]"], 240.8, "Quatrième principe", hl=W("vérité", 240.7), size=90)
tg(S, 440, "Achats cachés", W("achats", 240.7), "", 36)
tg(S, 520, "Dettes cachées", W("dettes", 240.7), "", 36)
tg(S, 600, "Petits mensonges pour éviter la dispute", W("mensonges", 240.7), "acc", 32)
stk(S, "baton-colis-cache", 1200, 220, 300, 241.4)

parole(249.6, "Éphésiens 4.25", W("Éphésiens", 249.6),
       f"« Rejetez donc le mensonge, et que chacun de vous {m(0, 'parle selon la vérité')} à son prochain ; car nous sommes {m(1, 'membres les uns des autres')}. »",
       253.4, 259.0, [W("parle", 253.3), W("membres", 253.3)], size=46)

S = nxt(259.5)
title(S, ["Cacher abîme", "la [confiance]"], 259.6, "Court terme, long terme", hl=W("confiance", 259.5), size=88)
tg(S, 450, "Tranquillité à court terme", W("tranquillité", 259.5), "", 34)
tg(S, 540, "Confiance abîmée à long terme", W("long", 259.5), "acc", 32)
stk(S, "baton-soucieux", 1150, 230, 280, 260.2)

S = nxt(272.8)
title(S, ["La vérité n'est pas", "un [tribunal]"], 272.9, "Avec douceur", hl=W("tribunal", 272.8), size=80)
tg(S, 450, "Elle se dit avec douceur", W("dit", 273.5), "", 34)
tg(S, 540, "Celui qui avoue n'est pas écrasé", W("écrasé", 272.8), "acc", 32)
stk(S, "couple-aveu-doux", 1050, 250, 540, 273.5)

S = nxt(284.2)
title(S, ["Le signe :", "tu [caches]"], 284.3, "Tu te reconnais ?", hl=W("caches", 284.2), size=96)
tg(S, 440, "Un message supprimé", W("supprimes", 284.2), "", 34)
tg(S, 520, "Un colis caché", W("colis", 284.2), "", 34)
tg(S, 600, "Un montant tu", W("montant", 284.2), "acc", 34)
stk(S, "baton-tiraille", 1150, 230, 300, 284.9)

S = nxt(295.0)
title(S, ["Un petit [aveu]", "avec douceur"], 295.1, "Ce que tu peux changer", hl=W("aveu", 295.0), size=88)
tg(S, 450, "Une chose, cette semaine", W("semaine", 295.0), "", 34)
tg(S, 540, "Mieux que dix reproches", W("reproches", 295.0), "acc", 36)
stk(S, "main-grace-releve", 1100, 250, 460, 295.7)

# ================================================================ 06 · Principe 5 : se servir l'un l'autre
S = nxt(301.8)
title(S, ["Principe 5 :", "se [servir]"], 301.9, "Le plus oublié", hl=W("servir", 301.8), size=100)
tg(S, 450, "Au lieu de chercher son propre intérêt", W("intérêt", 301.8), "acc", 32)
stk(S, "couple-remerciement-fleur", 1050, 250, 520, 302.5)

parole(308.3, "Philippiens 2.4", W("Philippiens", 308.3),
       f"« Que chacun de vous, au lieu de considérer ses propres intérêts, {m(0, 'considère aussi ceux des autres')}. »",
       311.4, 316.9, [W("considère", 311.3)], size=52)

S = nxt(317.4)
title(S, ["Regarde [aussi]", "l'autre"], 317.5, "Ce que change le verset", hl=W("aussi", 317.4), size=96)
tg(S, 450, "Pas s'oublier soi-même", W("oublier", 317.4), "", 34)
tg(S, 540, "« De quoi a-t-il besoin ? »", W("besoin", 317.4), "acc", 34)
stk(S, "couple-don", 1050, 250, 520, 318.1)

S = nxt(329.4)
title(S, ["Épargnant,", "[profiteur] ?"], 329.5, "Deux tempéraments", hl=W("profiter", 329.4), size=96)
tg(S, 440, "Celui qui épargne : la sécurité", W("sécurité", 329.4), "", 32)
tg(S, 520, "Celui qui profite : la joie", W("joie", 329.4), "", 32)
tg(S, 600, "Ils se complètent", W("complètent", 329.4), "acc", 36)
stk(S, "epargnant-profiteur-equilibre", 1050, 250, 540, 330.1)

S = nxt(343.2)
title(S, ["Le signe : vous", "vous [reprochez]"], 343.3, "Tu te reconnais ?", hl=W("reprochez", 343.2), size=84)
tg(S, 450, "Vos habitudes, l'un à l'autre", W("habitudes", 343.2), "", 34)
tg(S, 540, "Au lieu de voir ce que chacun apporte", W("apporte", 343.2), "acc", 30)
stk(S, "baton-nuage-inquiet", 1150, 200, 270, 343.9)

S = nxt(348.7)
title(S, ["Ce qui te", "[rassure]"], 348.8, "Ce que tu peux changer", hl=W("rassure", 348.7), size=96)
tg(S, 430, "Demande à ton conjoint", W("conjoint", 348.7), "", 34)
tg(S, 510, "Écoute sans te défendre", W("défendre", 348.7), "", 34)
tg(S, 590, "Dis ce qui te rassure", W("toi", 352.0), "acc", 34)
stk(S, "couple-cafe-calme", 1050, 250, 540, 349.4)

# ================================================================ 07 · La réunion de 20 minutes
S = nxt(356.6)
title(S, ["La réunion de", "[20 minutes]"], 356.7, "Passons à la pratique", hl=W("réunion", 356.6), size=96)
tg(S, 450, "Ce que je t'ai promis", W("promise", 356.6), "acc", 38)
stk(S, "horloge-vingt-minutes", 1100, 240, 460, 357.3)

S = nxt(360.9)
title(S, ["Un moment", "[calme]"], 361.0, "Choisissez", hl=W("calme", 360.9), size=100)
tg(S, 430, "Chaque semaine ou chaque mois", W("semaine", 360.9), "", 32)
tg(S, 510, "À la même heure", W("heure", 360.9), "", 34)
tg(S, 590, "Pas en pleine dispute", W("dispute", 360.9), "", 34)
tg(S, 670, "Pas fatigués au coucher", W("coucher", 360.9), "acc", 34)
stk(S, "calendrier-mois", 1100, 260, 440, 361.6)

S = nxt(368.1)
title(S, ["Étape 1 :", "dire [merci]"], 368.2, "5 minutes", hl=W("merci", 368.1), size=96)
tg(S, 450, "Un merci sincère", W("sincère", 368.1), "", 36)
tg(S, 540, "Pour ce que l'autre a fait", W("famille", 368.1), "acc", 34)
stk(S, "couple-remerciement-fleur", 1050, 250, 520, 368.8)

S = nxt(374.8)
title(S, ["Étape 2 :", "[regarder] les comptes"], 374.9, "10 minutes", hl=W("regardez", 374.8), size=80)
tg(S, 450, "Ce qui est rentré, ce qui est sorti", W("rentré", 374.8), "", 32)
tg(S, 540, "Sans reproche", W("reproche", 374.8), "acc", 36)
stk(S, "couple-table-cafe-comptes", 1050, 250, 560, 375.5)

S = nxt(382.6)
title(S, ["Étape 3 :", "[une] décision"], 382.7, "5 minutes", hl=W("seule", 382.6), size=96)
tg(S, 450, "Une décision ensemble", W("décision", 382.6), "", 36)
tg(S, 540, "Une chose à améliorer", W("améliorer", 382.6), "acc", 36)
stk(S, "baton-ecrit-liste", 1100, 250, 340, 383.3)

S = nxt(389.7)
title(S, ["Besoin d'[aide] ?"], 389.8, "Pour en parler à deux", hl=W("difficulté", 389.7), size=100)
tg(S, 450, "Un conseiller en budget", W("conseiller", 389.7), "", 34)
tg(S, 540, "Un couple de confiance de l'église", W("église", 389.7), "acc", 32)
stk(S, "couple-conseiller-table", 1050, 250, 560, 390.4)

# ================================================================ 08 · Idées fausses
S = nxt(396.6)
title(S, ["Cinq [idées fausses]", "à éviter"], 396.7, "Attention", hl=W("idées", 396.6), size=84)
tg(S, 450, "Elles transforment ce message en poids", W("poids", 396.6), "acc", 30)
stk(S, "drapeau-rouge", 1150, 270, 300, 397.3)

S = nxt(401.9)
title(S, ["Idée fausse 1 :", "« Qui gagne [décide] »"], 402.0, "Non", hl=W("décide", 401.9), size=72)
tg(S, 450, "Le travail à la maison compte aussi", W("maison", 401.9), "", 30)
tg(S, 540, "Les grandes décisions : à deux", W("prennent", 401.9), "acc", 32)
stk(S, "balance-juste-coche", 1100, 250, 440, 402.6)

S = nxt(412.6)
title(S, ["Idée fausse 2 :", "« Un seul [gère] »"], 412.7, "Non", hl=W("gérer", 412.6), size=76)
tg(S, 450, "Un responsable du suivi : oui", W("responsable", 412.6), "", 32)
tg(S, 540, "L'autre connaît et participe", W("participer", 412.6), "acc", 34)
stk(S, "baton-budget", 1100, 250, 340, 413.3)

S = nxt(421.6)
title(S, ["Idée fausse 3 :", "« Comptes [séparés] »"], 421.7, "Pas forcément", hl=W("séparés", 421.6), size=72)
tg(S, 450, "Pas forcément un manque de confiance", W("forcément", 421.6), "", 30)
tg(S, 540, "La transparence, le projet commun", W("transparence", 421.6), "acc", 32)
stk(S, "epargnant-profiteur-equilibre", 1050, 250, 540, 422.3)

S = nxt(430.9)
title(S, ["Idée fausse 4 :", "« Mieux [éviter] »"], 431.0, "Non plus", hl=W("éviter", 430.9), size=76)
tg(S, 450, "Le silence aggrave les choses", W("aggrave", 430.9), "", 34)
tg(S, 540, "Petites conversations régulières", W("petites", 430.9), "acc", 32)
stk(S, "baton-serein", 1100, 260, 300, 431.6)

S = nxt(441.9)
title(S, ["Idée fausse 5 :", "« Tout [parfait] »"], 442.0, "Non", hl=W("parfaitement", 441.9), size=76)
tg(S, 450, "Un pas à la fois", W("fois", 441.9), "", 36)
tg(S, 540, "La grâce : se pardonner, recommencer", W("grâce", 441.9), "acc", 30)
stk(S, "main-grace-releve", 1100, 250, 460, 442.6)

S = nxt(451.3)
title(S, ["Argent qui", "[contrôle] ?"], 451.4, "Une précision importante", hl=W("contrôler", 451.3), size=92)
tg(S, 430, "T'isoler, te faire peur", W("isoler", 451.3), "", 34)
tg(S, 510, "Ou des violences", W("violences", 451.3), "", 34)
tg(S, 590, "Parles-en : un professionnel, une association", W("association", 451.3), "acc", 30)
stk(S, "colombe", 1150, 270, 300, 452.0, rot=3)

S = nxt(465.2)
title(S, ["Pense à un [jardin]", "à deux"], 465.3, "Un pas à la fois", hl=W("jardin", 465.2), size=84)
tg(S, 450, "Pas en ordre en un jour", W("ordre", 465.2), "", 34)
tg(S, 540, "Chacun arrose, désherbe, plante", W("arrose", 465.2), "acc", 32)
stk(S, "couple-jardin-arrosoirs", 1050, 250, 560, 465.9)

# ================================================================ 09 · Exemple
S = nxt(476.2)
title(S, ["Un exemple :", "[Julien] et Amandine"], 476.3, "Prenons", hl=W("Julien", 476.2), size=80)
stk(S, "couple-heureux", 1050, 270, 520, 476.9)

S = nxt(477.9)
title(S, ["Julien gère [tout],", "Amandine subit"], 478.0, "Ils n'osent plus en parler", hl=W("gère", 477.9), size=76)
tg(S, 450, "Cela finit toujours mal", W("mal", 477.9), "", 34)
tg(S, 540, "Un petit achat caché", W("achat", 477.9), "acc", 34)
stk(S, "baton-nuage-inquiet", 1150, 200, 270, 478.6)

S = nxt(488.7)
title(S, ["Un dimanche :", "la [réunion]"], 488.8, "20 minutes", hl=W("réunion", 488.7), size=92)
tg(S, 450, "Un merci, un peu maladroit", W("maladroitement", 488.7), "", 32)
tg(S, 540, "Les comptes, ensemble", W("ensemble", 488.7), "acc", 34)
stk(S, "couple-remerciement-fleur", 1050, 250, 520, 489.4)

S = nxt(498.6)
title(S, ["Une [décision],", "une amélioration"], 498.7, "Choisies à deux", hl=W("décision", 498.6), size=80)
tg(S, 450, "Une somme perso mensuelle chacun", W("somme", 498.6), "", 32)
tg(S, 540, "Se retrouver chaque dimanche", W("dimanche", 498.6), "acc", 32)
stk(S, "enveloppes-budget", 1100, 260, 380, 499.3, rot=-2)

S = nxt(509.2)
title(S, ["Rien de", "[spectaculaire]"], 509.3, "Quelques mois plus tard", hl=W("changé", 509.2), size=84)
tg(S, 430, "Revenus inchangés", W("changé", 509.2), "", 34)
tg(S, 510, "Plus calmes, plus rien de caché", W("calmement", 509.2), "", 32)
tg(S, 590, "Un peu moins de tension", W("tension", 509.2), "acc", 34)
stk(S, "couple-cafe-calme", 1050, 250, 540, 509.9)

S = nxt(518.2)
title(S, ["Ce qu'ils", "n'ont [pas fait]"], 518.3, "Remarque", hl=W("fait", 518.2), size=90)
tg(S, 430, "Pas de grande résolution", W("résolution", 518.2), "", 32)
tg(S, 510, "Pas de reproches, pas de honte", W("honte", 518.2), "", 32)
tg(S, 590, "Un rendez-vous régulier", W("rendez-vous", 518.2), "", 32)
tg(S, 670, "Un regard honnête", W("honnête", 518.2), "acc", 32)
stk(S, "escalier-trois-marches", 1100, 260, 420, 518.9)

S = nxt(527.7)
title(S, ["Un [exemple],", "pas un témoignage"], 527.8, "À retenir", hl=W("exemple", 527.7), size=78)
tg(S, 450, "Aucune méthode ne garantit un résultat", W("garantit", 527.7), "acc", 32)
stk(S, "colombe", 1100, 280, 300, 528.4, rot=3)

# ================================================================ 10 · Récapitulatif et action
S = nxt(533.8)
title(S, ["L'[essentiel]"], 533.9, "Retenons", hl=534.2, size=96)
stk(S, "livre-croix-ouvert", 1050, 300, 420, 534.0, rot=-3)

S = nxt(535.8)
title(S, ["Cinq [principes]"], 535.9, "À retenir", hl=W("principes", 535.8) if False else 536.4, size=96)
tg(S, 420, "1 · Parler d'argent régulièrement", W("régulièrement", 535.8), "", 30)
tg(S, 500, "2 · Former une seule équipe", W("équipe", 535.8), "", 30)
tg(S, 580, "3 · Planifier ensemble", W("planifier", 535.8), "", 30)
tg(S, 660, "4 · Dire la vérité avec douceur", W("vérité", 535.8), "", 30)
tg(S, 740, "5 · Se servir l'un l'autre", W("servir", 535.8), "acc", 30)
stk(S, "liste-cinq-etapes", 1250, 260, 400, 536.5, rot=-1)

S = nxt(549.2)
title(S, ["Cinq principes,", "cinq [passages]"], 549.3, "Rappel", hl=W("passage", 549.2), size=84)
tg(S, 420, "Deux qui marchent ensemble", W("marchent", 549.2), "", 30)
tg(S, 500, "Une seule chair", W("chair", 549.2), "", 30)
tg(S, 580, "La tour que l'on calcule", W("tour", 549.2), "", 30)
tg(S, 660, "La vérité à son prochain", W("prochain", 549.2), "", 30)
tg(S, 740, "Les intérêts des autres", W("intérêts", 549.2), "acc", 30)
stk(S, "couple-lit-bible", 1200, 260, 520, 549.9)

S = nxt(560.0)
title(S, ["Simple,", "avec [constance]"], 560.1, "Aucun grand revenu requis", hl=W("constance", 560.0), size=88)
tg(S, 450, "Un peu d'humilité", W("humilité", 560.0), "", 36)
tg(S, 540, "Un peu de constance", W("constance", 560.0), "acc", 36)
stk(S, "baton-patient-calme", 1100, 260, 380, 560.7)

S = nxt(567.8)
title(S, ["Cette semaine :", "[la réunion]"], 567.9, "Ton action", hl=W("réunion", 567.8), size=90)
tg(S, 440, "Un merci", W("merci", 567.8), "", 36)
tg(S, 520, "Un regard sur les comptes", W("regard", 567.8), "", 36)
tg(S, 600, "Une seule décision", W("décision", 567.8), "acc", 36)
stk(S, "horloge-vingt-minutes", 1100, 260, 460, 568.5)

S = nxt(574.6)
title(S, ["Quel principe", "manque le [plus] ?"], 574.7, "Et toi", hl=W("manque", 574.6), size=80)
stk(S, "baton-pense", 1150, 230, 260, 575.3)
cta = put(S, 80, 470, '<svg viewBox="0 0 120 100"><path d="M10 12 h100 a8 8 0 0 1 8 8 v46 a8 8 0 0 1 -8 8 h-58 l-22 20 v-20 h-20 a8 8 0 0 1 -8 -8 v-46 a8 8 0 0 1 8 -8 z"/></svg>Réponds en commentaire', "cta")
blur_in(cta, W("commentaire", 574.6) - 0.6, 14)
sfx("click", W("commentaire", 574.6) - 0.6, 0.8)
tg(S, 620, "Abonne-toi", W("abonne", 586.0), "acc", 56)

cam(VOICE_END + 0.2, "all")

# ================================================================ assemble
build(
    chapters=[("01", "Introduction", 0, 60.2), ("02", "Principes 1 et 2", 60.2, 185.5), ("03", "Principes 3 à 5", 185.5, 356.6),
              ("04", "Réunion et idées fausses", 356.6, 476.2), ("05", "Exemple", 476.2, 533.8), ("06", "À retenir", 533.8, DUR)],
    suppress=SUP + [(VOICE_END + 0.3, DUR)],
    endcard={"kicker": "Abonne-toi", "title": "Foi et [Finances]", "button": "S'abonner",
             "stickers": [("livre-croix-ferme", 140, 620, 320, -6), ("baton-priere", 1560, 560, 240, 4)]},
    endcard_t=VOICE_END + 0.8,
)
