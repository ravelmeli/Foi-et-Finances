"""Vidéo longue « Comment augmenter ses revenus sans compromettre ses valeurs » — style 02 en 16:9, ~10 min.
5 passages (séquence « Parole » identique), appel à s'abonner au milieu, plan de 20 minutes, 5 idées fausses, exemple (Samuel), récapitulatif.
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

THEME = {"brand": "Foi et Finances", "title": "Foi et Finances - Augmenter ses revenus sans compromettre ses valeurs", "lang": "fr"}
COLS, ROWS = 10, 9
VOICE_END = 580.4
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
title(S, ["Gagner [plus]", "sans trahir"], 0.1, "Les prix montent, le salaire non", hl=W("plus", 0.0), size=96)
tg(S, 450, "Un salaire qui ne suit pas", W("salaire", 0.0), "", 38)
tg(S, 540, "Sans renier ses valeurs", W("trahir", 0.0), "acc", 38)
stk(S, "baton-presse", 1100, 240, 340, 0.6)

S = nxt(12.6)
title(S, ["Pas pour promettre", "la [richesse]"], 12.7, "Une chose très importante", hl=W("richesse", 12.6), size=80)
tg(S, 450, "Vouloir gagner plus n'est pas un péché", W("péché", 12.6), "", 32)
tg(S, 540, "Mais aucune garantie de résultat", W("garantit", 12.6), "acc", 34)
stk(S, "balance-juste-coche", 1100, 260, 440, 13.3)

S = nxt(23.2)
title(S, ["Des [repères]", "solides"], 23.3, "Ce que la Bible donne", hl=W("repères", 23.2), size=96)
tg(S, 430, "La qualité du travail", W("qualité", 23.2), "", 36)
tg(S, 510, "Les compétences", W("compétences", 23.2), "", 36)
tg(S, 590, "L'honnêteté", W("honnêteté", 23.2), "", 36)
tg(S, 670, "Les limites et la générosité", W("générosité", 23.2), "acc", 34)
stk(S, "boussole", 1100, 240, 420, 23.9)

S = nxt(32.9)
title(S, ["Au [programme]"], 33.0, "Dans cette vidéo", hl=33.6)
tg(S, 420, "5 passages", W("cinq", 32.9, 0), "", 40)
tg(S, 500, "5 principes pour gagner plus", W("cinq", 32.9, 1), "", 38)
tg(S, 580, "Un plan de 20 minutes", W("plan", 32.9), "acc", 40)
stk(S, "liste-cinq-etapes", 1100, 240, 380, 33.6, rot=-1)

S = nxt(42.7)
title(S, ["Reste jusqu'à", "[la fin]"], 42.8, "Le plus important", hl=W("fin", 42.7), size=96)
tg(S, 450, "Le 4e principe protège tout le reste", W("protège", 42.7), "", 32)
tg(S, 540, "Un plan simple pour cette semaine", W("plan", 46.0), "acc", 34)
stk(S, "horloge-vingt-minutes", 1100, 240, 460, 43.4)

S = nxt(49.5)
title(S, ["Pas un conseil", "[personnalisé]"], 49.6, "Une précision importante", hl=W("personnalisé", 49.5), size=78)
tg(S, 450, "Une réflexion biblique générale", W("réflexion", 49.5), "", 36)
tg(S, 540, "À adapter à ta situation", W("adaptes", 49.5), "acc", 38)
stk(S, "baton-pense", 1150, 230, 270, 50.2)
hit(W("personnalisé", 49.5), 0.8)

# ================================================================ 02 · Principe 1 : travailler avec soin
S = nxt(57.7)
title(S, ["Principe 1 :", "travailler avec [soin]"], 58.0, "Premier principe", hl=W("soin", 58.8), size=80)
tg(S, 450, "Pas seulement pour un patron", W("patron", 58.8), "acc", 36)
stk(S, "baton-travail-soigne", 1100, 250, 330, 59.5)

parole(64.2, "Colossiens 3.23", W("Colossiens", 64.2),
       f"« Tout ce que vous faites, faites-le de bon cœur, comme {m(0, 'pour le Seigneur')} et non pour des hommes. »",
       68.0, 72.6, [W("Seigneur", 68.0)], size=52, ref_label="COLOSSIENS 3.23")

S = nxt(72.9)
title(S, ["Pourquoi on", "travaille [bien]"], 73.0, "Ce que dit le verset", hl=W("pourquoi", 72.9), size=88)
tg(S, 450, "Pas une promesse d'augmentation", W("augmentation", 72.9), "", 32)
tg(S, 540, "Une valeur aux yeux de Dieu", W("valeur", 72.9), "acc", 34)
stk(S, "balance-travail-famille", 1050, 250, 460, 73.6)

S = nxt(82.4)
title(S, ["Des portes", "qui [s'ouvrent]"], 82.5, "Un terrain favorable", hl=W("portes", 82.4), size=88)
tg(S, 450, "Plus de responsabilités", W("responsabilités", 82.4), "", 34)
tg(S, 540, "Une recommandation", W("recommande", 82.4), "", 34)
tg(S, 630, "Pas une garantie", W("garantie", 82.4), "acc", 36)
stk(S, "escalier-revenu-progres", 1100, 260, 420, 83.1)

S = nxt(93.0)
title(S, ["Le signe qui", "[ne trompe pas]"], 93.1, "Tu te reconnais ?", hl=W("trompe", 93.0), size=84)
tg(S, 440, "Tu fais le minimum", W("minimum", 93.0), "", 36)
tg(S, 520, "Tu comptes les minutes", W("minutes", 93.0), "acc", 36)
stk(S, "drapeau-rouge", 1150, 270, 300, 93.7)

S = nxt(98.9)
title(S, ["Une tâche,", "un peu [mieux]"], 99.0, "Ce que tu peux changer", hl=W("mieux", 98.9), size=88)
tg(S, 450, "Une tâche de ta semaine", W("tâche", 98.9), "", 34)
tg(S, 540, "Par respect pour ton travail", W("respect", 98.9), "acc", 34)
stk(S, "baton-travail-soigne", 1100, 250, 330, 99.6)

# ================================================================ 03 · Principe 2 : développer ses compétences
S = nxt(107.9)
title(S, ["Principe 2 :", "les [compétences]"], 108.2, "Deuxième principe", hl=W("compétences", 107.9), size=84)
tg(S, 450, "Celui qui apprend garde des portes ouvertes", W("portes", 107.9), "acc", 28)
stk(S, "baton-apprend-livre-outils", 1050, 250, 340, 108.6)

parole(113.5, "Proverbes 22.29", W("Proverbes", 113.5),
       f"« Si tu vois un homme {m(0, 'habile dans son ouvrage')}, il se tiendra auprès des rois ; il ne se tiendra pas auprès des gens obscurs. »",
       116.2, 121.9, [W("habile", 116.2)], size=48, ref_label="PROVERBES 22.29")

S = nxt(122.5)
title(S, ["Pas de promesse", "[magique]"], 122.6, "Ce que dit le proverbe", hl=W("magique", 122.5), size=84)
tg(S, 450, "La compétence se remarque", W("remarque", 122.5), "", 34)
tg(S, 540, "Et se recherche", W("recherche", 122.5), "acc", 36)
stk(S, "feuille-trois-forces", 1050, 250, 400, 123.2)

S = nxt(127.9)
title(S, ["Une [compétence]", "de plus"], 128.0, "Ce qui change le regard", hl=W("compétence", 127.9), size=88)
tg(S, 430, "Une formation", W("formation", 127.9), "", 36)
tg(S, 510, "Un diplôme", W("diplôme", 127.9), "", 36)
tg(S, 590, "Un savoir-faire concret", W("concret", 127.9), "acc", 36)
stk(S, "escalier-revenu-progres", 1100, 260, 420, 128.6)

S = nxt(139.8)
title(S, ["Les mêmes choses,", "[depuis des années]"], 139.9, "Le signe", hl=W("années", 139.8), size=72)
tg(S, 450, "Rien de nouveau appris", W("rien", 139.8), "", 34)
tg(S, 540, "Fatigué d'être payé pareil", W("fatigué", 139.8), "acc", 34)
stk(S, "baton-nuage-inquiet", 1150, 200, 270, 140.5)

S = nxt(145.4)
title(S, ["Trois forces,", "[une] à apprendre"], 145.5, "Ce que tu peux changer", hl=W("seule", 145.4), size=80)
tg(S, 450, "Trois choses que tu fais bien", W("trois", 145.4), "", 34)
tg(S, 540, "Une à apprendre en trois mois", W("mois", 145.4), "acc", 34)
stk(S, "feuille-trois-forces", 1050, 250, 400, 146.1)

S = nxt(152.9)
title(S, ["Si cette vidéo", "t'[aide]…"], 153.0, "Un instant", hl=W("aide", 152.9))
tg(S, 450, "Abonne-toi", W("abonne", 152.9) + 0.2, "acc", 72)
tg(S, 600, "Chaque semaine, un principe biblique simple", W("chaque", 156.9) + 0.2, "", 34)
stk(S, "croix-verte", 1200, 280, 260, 153.6, rot=-3)
stk(S, "baton-lit-livre", 1520, 300, 300, 154.0, rot=2)
bw("Abonne-toi", W("abonne", 152.9) + 0.4, 1.0)

# ================================================================ 04 · Principe 3 : refuser les raccourcis
S = nxt(161.3)
title(S, ["Principe 3 :", "refuser les [raccourcis]"], 161.6, "Troisième principe", hl=W("raccourcis", 161.3), size=76)
tg(S, 450, "Les gains rapides", W("gains", 161.3), "", 36)
tg(S, 540, "Les systèmes miracles", W("miracles", 161.3), "", 36)
tg(S, 630, "Les arrangements douteux", W("douteux", 161.3), "acc", 34)
stk(S, "baton-refuse-promesse-miracle", 1100, 250, 340, 162.0)

parole(167.8, "Proverbes 28.20", W("Proverbes", 167.8),
       f"« L'homme fidèle est comblé de bénédictions, mais celui qui est {m(0, 'pressé de s\'enrichir')} ne reste pas impuni. »",
       170.5, 176.6, [W("pressé", 170.5)], size=50, ref_label="PROVERBES 28.20")

S = nxt(177.0)
title(S, ["Deux [chemins]"], 177.1, "Ce que dit le verset", hl=W("chemins", 177.0), size=100)
tg(S, 430, "La fidélité : elle avance doucement", W("fidélité", 177.0), "", 32)
tg(S, 510, "La hâte : elle prend des raccourcis", W("hâte", 177.0), "acc", 32)
stk(S, "baton-carrefour", 1100, 250, 380, 177.7)

S = nxt(188.1)
title(S, ["Les promesses", "de [gains faciles]"], 188.2, "Méfie-toi", hl=W("faciles", 188.1), size=80)
tg(S, 430, "Recruter d'autres personnes", W("recruter", 188.1), "", 32)
tg(S, 510, "Des résultats garantis", W("garantissent", 188.1), "", 34)
tg(S, 590, "Beaucoup, vite, sans effort : alerte", W("alerte", 188.1), "acc", 30)
stk(S, "baton-tente-promo", 1100, 250, 360, 188.8)

S = nxt(199.8)
title(S, ["Tes propres", "[arrangements]"], 199.9, "Méfie-toi aussi", hl=W("arrangements", 199.8), size=88)
tg(S, 430, "Travailler au noir", W("noir", 199.8), "", 34)
tg(S, 510, "Gonfler un chiffre", W("gonfler", 199.8), "", 34)
tg(S, 590, "Un service présenté de façon trompeuse", W("trompeuse", 199.8), "acc", 30)
stk(S, "baton-appat-brillant", 1100, 260, 340, 200.5)

S = nxt(212.6)
title(S, ["Tu préfères", "[ne pas en parler]"], 212.7, "Le signe", hl=W("parler", 212.6), size=80)
tg(S, 450, "Pas vraiment malhonnête, mais…", W("malhonnête", 212.6), "acc", 32)
stk(S, "baton-soucieux", 1150, 230, 280, 213.3)

S = nxt(218.4)
title(S, ["Une question", "[simple]"], 218.5, "Ce que tu peux changer", hl=W("simple", 218.4), size=96)
tg(S, 430, "Pourrais-je l'expliquer calmement", W("expliquer", 218.4), "", 32)
tg(S, 510, "à quelqu'un que je respecte ?", W("respecte", 218.4), "", 32)
tg(S, 590, "Si non : mauvais signe", W("signe", 226.0), "acc", 36)
stk(S, "baton-test-trois", 1100, 250, 360, 219.1)

# ================================================================ 05 · Principe 4 : garder des limites
S = nxt(228.8)
title(S, ["Principe 4 :", "garder des [limites]"], 229.1, "Celui qui protège tout le reste", hl=W("limites", 228.8), size=80)
tg(S, 450, "Gagner plus, mais pas à n'importe quel prix", W("prix", 228.8), "acc", 30)
stk(S, "jauge-limite", 1100, 250, 380, 229.5)

parole(235.0, "Marc 8.36", W("Marc", 235.0),
       f"« Et que servirait-il à un homme de gagner tout le monde, s'il {m(0, 'perdait son âme')} ? »",
       238.4, 242.9, [W("perdait", 238.4)], size=56, ref_label="MARC 8.36")

S = nxt(243.4)
title(S, ["Une question de", "[priorités]"], 243.5, "Ce que dit Jésus", hl=W("priorités", 243.4), size=88)
tg(S, 430, "Jésus ne condamne pas le travail", W("condamne", 243.4), "", 32)
tg(S, 510, "Un mariage abîmé : trop cher", W("mariage", 243.4), "", 32)
tg(S, 590, "Des enfants que l'on ne voit plus", W("enfants", 243.4), "acc", 32)
stk(S, "balance-travail-famille", 1050, 250, 460, 244.1)

S = nxt(256.1)
title(S, ["Ce que tu refuses", "de [sacrifier]"], 256.2, "Décide-le avant", hl=W("sacrifier", 256.1), size=80)
tg(S, 420, "Ta santé, ton repos", W("repos", 256.1), "", 34)
tg(S, 500, "Ta famille", W("famille", 256.1), "", 34)
tg(S, 580, "Ta vie spirituelle", W("spirituelle", 256.1), "", 34)
tg(S, 660, "Ton honnêteté", W("honnêteté", 256.1), "acc", 34)
stk(S, "baton-repos-dimanche", 1100, 260, 340, 256.8)

S = nxt(265.9)
title(S, ["Toujours plus,", "[épuisé]"], 266.0, "Le signe", hl=W("épuisé", 265.9), size=96)
tg(S, 450, "Tu ne sais plus pourquoi tu cours", W("cours", 265.9), "acc", 32)
stk(S, "baton-fardeau", 1150, 230, 300, 266.6)

S = nxt(270.9)
title(S, ["Trois [limites]", "claires"], 271.0, "Ce que tu peux changer", hl=W("limites", 270.9), size=96)
tg(S, 430, "Un soir par semaine pour ta famille", W("soir", 270.9), "", 30)
tg(S, 510, "Un jour de repos", W("jour", 270.9), "", 34)
tg(S, 590, "Aucun travail qui t'oblige à mentir", W("mentir", 270.9), "acc", 30)
stk(S, "calendrier-repos", 1100, 260, 420, 271.6)

# ================================================================ 06 · Principe 5 : gagner pour donner
S = nxt(282.2)
title(S, ["Principe 5 :", "gagner pour [donner]"], 282.5, "Cinquième principe", hl=W("donner", 282.2), size=80)
tg(S, 450, "Un but qui dépasse ta propre sécurité", W("dépasse", 282.2), "acc", 30)
stk(S, "baton-gagne-pour-donner", 1100, 250, 340, 282.9)

parole(288.5, "Éphésiens 4.28", W("Éphésiens", 288.5),
       f"« Qu'il travaille, en faisant de ses mains ce qui est bien, afin {m(0, 'd\'avoir de quoi donner')} à celui qui est dans le besoin. »",
       291.6, 296.9, [W("donner", 291.6)], size=48, ref_label="ÉPHÉSIENS 4.28")

S = nxt(297.3)
title(S, ["Avoir de quoi [aider]"], 297.4, "Une belle raison de travailler", hl=W("aider", 297.3), size=88)
tg(S, 450, "Pas seulement acheter davantage", W("davantage", 297.3), "", 32)
tg(S, 540, "Partager, soutenir, servir", W("servir", 297.3), "acc", 34)
stk(S, "main-ouverte-don", 1050, 250, 440, 298.0)

S = nxt(307.7)
title(S, ["Ajouter une", "[intention]"], 307.8, "Pas au-delà de tes moyens", hl=W("intention", 307.7), size=92)
tg(S, 450, "Quelle part puis-je ouvrir aux autres ?", W("part", 312.0), "acc", 30)
stk(S, "baton-donne", 1100, 250, 340, 308.4)

S = nxt(316.6)
title(S, ["Chaque euro de plus", "[disparaît]"], 316.7, "Le signe", hl=W("disparaît", 316.6), size=72)
tg(S, 450, "Dans de nouvelles dépenses", W("dépenses", 316.6), "acc", 34)
stk(S, "seau-perce", 1100, 250, 340, 317.3)

S = nxt(322.0)
title(S, ["Une petite part", "[décidée] d'avance"], 322.1, "Ce que tu peux changer", hl=W("avance", 322.0), size=76)
tg(S, 450, "De chaque augmentation, même modeste", W("modeste", 322.0), "", 30)
tg(S, 540, "Avant que l'argent arrive", W("arrive", 330.0), "acc", 34)
stk(S, "enveloppe-don", 1100, 260, 320, 322.7)

# ================================================================ 07 · Plan de 20 minutes
S = nxt(332.6)
title(S, ["Le plan de", "[20 minutes]"], 332.7, "Passons à la pratique", hl=W("vingt", 332.6), size=96)
tg(S, 450, "Ce que je t'ai promis", W("promis", 332.6), "acc", 38)
stk(S, "horloge-vingt-minutes", 1100, 240, 460, 333.3)

S = nxt(338.1)
title(S, ["Étape 1 :", "tes [3 forces]"], 338.2, "5 minutes", hl=W("fais", 338.1, 0), size=90)
tg(S, 450, "Trois choses que tu fais bien", W("choses", 338.1), "", 34)
tg(S, 540, "Un savoir-faire, une qualité, un service", W("service", 338.1), "acc", 30)
stk(S, "feuille-trois-forces", 1050, 250, 400, 338.8)

S = nxt(346.2)
title(S, ["Étape 2 :", "une seule [piste]"], 346.3, "10 minutes", hl=W("piste", 346.2), size=84)
tg(S, 430, "Demander une évolution", W("évolution", 346.2), "", 34)
tg(S, 510, "Apprendre une compétence", W("compétence", 350.0), "", 34)
tg(S, 590, "Un petit service honnête", W("honnête", 350.0), "", 34)
tg(S, 670, "Une seule, pas dix", W("seule", 356.0), "acc", 36)
stk(S, "baton-choisit-une-piste", 1100, 260, 340, 346.9)

S = nxt(358.5)
title(S, ["Étape 3 :", "une [limite]"], 358.6, "5 minutes", hl=W("limite", 358.5), size=96)
tg(S, 450, "Une limite que tu refuses de franchir", W("franchir", 358.5), "", 32)
tg(S, 540, "Une première action pour la semaine", W("action", 358.5), "acc", 32)
stk(S, "baton-ecrit-liste", 1100, 250, 340, 359.2)

S = nxt(368.4)
title(S, ["Demander une", "[augmentation]"], 368.5, "Un mot là-dessus", hl=W("augmentation", 368.4), size=84)
tg(S, 430, "Trois faits concrets", W("faits", 368.4), "", 34)
tg(S, 510, "Un moment calme", W("calme", 368.4), "", 34)
tg(S, 590, "Avec respect, sans menace", W("menace", 368.4), "acc", 34)
stk(S, "baton-demande-calme-bureau", 1050, 250, 400, 369.1)

S = nxt(381.6)
title(S, ["Si la réponse", "est [non]"], 381.7, "Ce n'est pas la fin", hl=W("fin", 381.6), size=92)
tg(S, 450, "Demande ce qui mène à un oui", W("oui", 381.6), "", 34)
tg(S, 540, "Dans six mois", W("mois", 381.6), "acc", 36)
stk(S, "escalier-trois-marches", 1100, 260, 420, 382.3)

S = nxt(391.3)
title(S, ["En [couple],", "ensemble"], 391.4, "Si tu es marié", hl=W("conjoint", 391.3), size=92)
tg(S, 450, "La décision touche toute la famille", W("famille", 391.3), "acc", 32)
stk(S, "couple-budget", 1050, 250, 520, 392.0)

# ================================================================ 08 · Idées fausses
S = nxt(396.8)
title(S, ["Cinq [idées fausses]", "à éviter"], 396.9, "Attention", hl=W("idées", 396.8), size=84)
tg(S, 450, "Elles transforment ce message en poids", W("poids", 396.8), "acc", 30)
stk(S, "drapeau-rouge", 1150, 270, 300, 397.5)

S = nxt(401.5)
title(S, ["Idée fausse 1 :", "« [Avarice] »"], 401.6, "Non", hl=W("avarice", 401.5), size=84)
tg(S, 450, "Subvenir aux besoins de sa famille", W("subvenir", 401.5), "", 30)
tg(S, 540, "Jésus dénonce l'attachement à l'argent", W("attachement", 401.5), "acc", 28)
stk(S, "balance-juste-coche", 1100, 250, 440, 402.2)

S = nxt(411.8)
title(S, ["Idée fausse 2 :", "« Dieu doit [m'enrichir] »"], 411.9, "Non plus", hl=W("enrichir", 411.8), size=68)
tg(S, 450, "Ce n'est pas un contrat", W("contrat", 411.8), "", 34)
tg(S, 540, "Des fidèles ont connu le manque", W("manque", 411.8), "acc", 32)
stk(S, "baton-patient-calme", 1100, 260, 340, 412.5)

S = nxt(422.6)
title(S, ["Idée fausse 3 :", "« Mes valeurs [me freinent] »"], 422.7, "Court terme, long terme", hl=W("freinent", 422.6), size=64)
tg(S, 450, "L'intégrité protège ta paix", W("paix", 422.6), "", 34)
tg(S, 540, "Et ta réputation", W("réputation", 422.6), "acc", 36)
stk(S, "baton-serein", 1100, 260, 300, 423.3)

S = nxt(435.6)
title(S, ["Idée fausse 4 :", "« Il faut [tout tenter] »"], 435.7, "Non", hl=W("tout", 435.6), size=72)
tg(S, 450, "Multiplier les pistes disperse", W("disperse", 435.6), "", 32)
tg(S, 540, "Une seule piste, avec constance", W("constance", 435.6), "acc", 32)
stk(S, "baton-choisit-une-piste", 1100, 260, 340, 436.3)

S = nxt(445.4)
title(S, ["Idée fausse 5 :", "« Trop [tard] »"], 445.5, "Non", hl=W("tard", 445.4), size=84)
tg(S, 450, "Chacun a des compétences", W("compétences", 445.4), "", 34)
tg(S, 540, "La grâce permet de recommencer", W("grâce", 445.4), "acc", 32)
stk(S, "main-grace-releve", 1100, 250, 460, 446.1)

S = nxt(455.4)
title(S, ["Situation [urgente] ?"], 455.5, "Une précision importante", hl=W("urgente", 455.4), size=92)
tg(S, 430, "Un loyer impayé", W("loyer", 455.4), "", 34)
tg(S, 510, "Des dettes qui s'accumulent", W("accumulent", 455.4), "", 34)
tg(S, 590, "Un conseiller en budget, une association", W("association", 455.4), "acc", 30)
stk(S, "couple-conseiller-table", 1050, 250, 560, 456.1)

S = nxt(467.5)
title(S, ["Pense à un [arbre]"], 467.6, "Un revenu qui grandit sainement", hl=W("arbre", 467.5), size=92)
tg(S, 450, "Pas en tirant sur les feuilles", W("feuilles", 467.5), "", 34)
tg(S, 540, "On l'enracine, on l'arrose, on le protège", W("arrose", 467.5), "acc", 30)
stk(S, "arbre-racines-fruits", 1100, 220, 440, 468.2)

# ================================================================ 09 · Exemple
S = nxt(478.8)
title(S, ["Un exemple :", "[Samuel]"], 478.9, "Prenons", hl=W("Samuel", 478.8), size=96)
tg(S, 450, "Il travaille dans un entrepôt", W("entrepôt", 478.8), "", 34)
tg(S, 540, "Les fins de mois sont tendues", W("tendues", 478.8), "acc", 34)
stk(S, "baton-fin-mois", 1100, 250, 340, 479.5)

S = nxt(485.5)
title(S, ["Une offre", "[trop belle]"], 485.6, "La tentation", hl=W("tenté", 485.5), size=92)
tg(S, 450, "De gros gains rapides en ligne", W("gains", 485.5), "acc", 32)
stk(S, "baton-tente-promo", 1100, 250, 360, 486.2)

S = nxt(489.3)
title(S, ["Un soir :", "le [plan]"], 489.4, "20 minutes", hl=W("plan", 489.3), size=96)
tg(S, 430, "Trois choses qu'il fait bien", W("trois", 489.3), "", 34)
tg(S, 510, "Une piste : une formation interne", W("formation", 498.5), "", 32)
tg(S, 590, "Une limite : pas de travail le dimanche", W("dimanche", 498.5), "acc", 30)
stk(S, "feuille-trois-forces", 1050, 250, 400, 490.0)

S = nxt(509.6)
title(S, ["Il refuse l'offre", "[trop belle]"], 509.7, "Quelques mois plus tard", hl=W("refuse", 509.6), size=80)
tg(S, 430, "Une formation proposée", W("formation", 512.0), "", 34)
tg(S, 510, "Un revenu qui progresse un peu", W("progresse", 512.0), "", 32)
tg(S, 590, "Et sa paix", W("paix", 512.0), "acc", 36)
stk(S, "baton-repos-dimanche", 1100, 260, 340, 510.3)

S = nxt(519.1)
title(S, ["Ce qu'il", "n'a [pas fait]"], 519.2, "Remarque", hl=W("fait", 519.1), size=90)
tg(S, 430, "Pas de raccourcis", W("raccourci", 519.1), "", 34)
tg(S, 510, "Pas de mensonges", W("mensonge", 519.1), "", 34)
tg(S, 590, "Pas de sacrifice de sa famille", W("sacrifice", 519.1), "", 32)
tg(S, 670, "Un plan simple et de la constance", W("constance", 519.1), "acc", 32)
stk(S, "escalier-revenu-progres", 1100, 260, 420, 519.8)

S = nxt(528.0)
title(S, ["Un [exemple],", "pas un témoignage"], 528.1, "À retenir", hl=W("exemple", 528.0), size=78)
tg(S, 450, "Aucune méthode ne garantit une augmentation", W("garantit", 528.0), "acc", 28)
stk(S, "colombe", 1100, 280, 300, 528.7, rot=3)

# ================================================================ 10 · Récapitulatif et action
S = nxt(534.8)
title(S, ["L'[essentiel]"], 534.9, "Retenons", hl=535.2, size=96)
stk(S, "livre-croix-ouvert", 1050, 300, 420, 535.0, rot=-3)

S = nxt(537.0)
title(S, ["Cinq [principes]"], 537.1, "À retenir", hl=537.6, size=96)
tg(S, 420, "1 · Travailler avec soin", W("soin", 537.0), "", 30)
tg(S, 500, "2 · Développer ses compétences", W("compétences", 537.0), "", 30)
tg(S, 580, "3 · Refuser les raccourcis", W("raccourcis", 537.0), "", 30)
tg(S, 660, "4 · Garder des limites", W("limites", 537.0), "", 30)
tg(S, 740, "5 · Gagner pour donner", W("donner", 537.0), "acc", 30)
stk(S, "liste-cinq-etapes", 1250, 260, 400, 537.7, rot=-1)

S = nxt(546.2)
title(S, ["Cinq principes,", "cinq [passages]"], 546.3, "Rappel", hl=W("passage", 546.2), size=84)
tg(S, 420, "Le travail fait pour le Seigneur", W("Seigneur", 546.2), "", 30)
tg(S, 500, "L'homme habile dans son ouvrage", W("habile", 546.2), "", 30)
tg(S, 580, "L'homme fidèle, qui ne se hâte pas", W("fidèle", 546.2), "", 30)
tg(S, 660, "L'âme que l'on ne sacrifie pas", W("sacrifie", 546.2), "", 30)
tg(S, 740, "Les mains qui travaillent pour donner", W("mains", 546.2), "acc", 30)
stk(S, "couple-lit-bible", 1200, 260, 520, 546.9)

S = nxt(557.7)
title(S, ["Simple,", "avec [patience]"], 557.8, "Aucun grand talent requis", hl=W("patience", 557.7), size=88)
tg(S, 450, "Un peu de patience", W("patience", 557.7), "", 36)
tg(S, 540, "Un peu d'intégrité", W("intégrité", 557.7), "acc", 36)
stk(S, "baton-patient-calme", 1100, 260, 380, 558.4)

S = nxt(564.9)
title(S, ["Cette semaine :", "le [plan]"], 565.0, "Ton action", hl=W("plan", 564.9), size=90)
tg(S, 440, "Trois points forts", W("points", 564.9), "", 36)
tg(S, 520, "Une seule piste", W("piste", 564.9), "", 36)
tg(S, 600, "Une limite", W("limite", 564.9), "acc", 36)
stk(S, "horloge-vingt-minutes", 1100, 260, 460, 565.6)

S = nxt(570.8)
title(S, ["Quel principe", "te manque le [plus] ?"], 570.9, "Et toi", hl=W("manque", 570.8), size=76)
stk(S, "baton-pense", 1150, 230, 260, 571.5)
cta = put(S, 80, 470, '<svg viewBox="0 0 120 100"><path d="M10 12 h100 a8 8 0 0 1 8 8 v46 a8 8 0 0 1 -8 8 h-58 l-22 20 v-20 h-20 a8 8 0 0 1 -8 -8 v-46 a8 8 0 0 1 8 -8 z"/></svg>Réponds en commentaire', "cta")
blur_in(cta, W("commentaire", 570.8) - 0.6, 14)
sfx("click", W("commentaire", 570.8) - 0.6, 0.8)
tg(S, 620, "Abonne-toi", W("abonne", 577.6), "acc", 56)

cam(VOICE_END + 0.2, "all")

# ================================================================ assemble
build(
    chapters=[("01", "Introduction", 0, 57.7), ("02", "Principes 1 et 2", 57.7, 161.3), ("03", "Principes 3 à 5", 161.3, 332.6),
              ("04", "Plan et idées fausses", 332.6, 478.8), ("05", "Exemple", 478.8, 534.8), ("06", "À retenir", 534.8, DUR)],
    suppress=SUP + [(VOICE_END + 0.3, DUR)],
    endcard={"kicker": "Abonne-toi", "title": "Foi et [Finances]", "button": "S'abonner",
             "stickers": [("livre-croix-ferme", 140, 620, 320, -6), ("baton-priere", 1560, 560, 240, 4)]},
    endcard_t=VOICE_END + 0.8,
)
