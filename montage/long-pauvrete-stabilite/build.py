"""Vidéo longue « Du manque à la stabilité : le chemin biblique » — style 02 en 16:9, ~10 min.
5 passages (séquence « Parole » identique), appel à s'abonner au milieu, plan de 20 minutes, 5 idées fausses, exemple (Thomas et Awa), récapitulatif.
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

THEME = {"brand": "Foi et Finances", "title": "Foi et Finances - De la pauvreté à la stabilité financière selon la Bible", "lang": "fr"}
COLS, ROWS = 10, 9
VOICE_END = 559.4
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
title(S, ["La fin du mois", "revient [trop vite]"], 0.1, "Tu travailles, tu fais attention", hl=W("trop", 0.0), size=84)
tg(S, 450, "Et pourtant, le manque", W("pourtant", 0.0), "acc", 36)
stk(S, "baton-fin-mois", 1150, 200, 300, 0.8)

S = nxt(5.3)
title(S, ["Un chemin vers la", "[stabilité] ?"], 5.4, "Sortir du manque", hl=W("stabilité", 5.3), size=84)
tg(S, 450, "De la pauvreté à la stabilité", W("pauvreté", 10.0), "", 32)
tg(S, 540, "Un pas après l'autre", W("après", 14.0), "acc", 36)
stk(S, "marcheur-montagne-sentier", 1100, 250, 540, 6.0)

S = nxt(18.4)
title(S, ["Pas de [prospérité]", "facile"], 18.5, "Une chose très importante", hl=W("prospérité", 18.4), size=84)
tg(S, 450, "Aucune promesse de richesse", W("promet", 18.4), "", 32)
tg(S, 540, "La pauvreté n'est jamais une faute", W("faute", 18.4), "acc", 30)
stk(S, "balance-juste-coche", 1100, 260, 440, 19.1)

S = nxt(31.7)
title(S, ["Des [repères]", "solides"], 31.8, "Ce que la Bible donne", hl=W("repères", 31.7), size=96)
tg(S, 420, "Un plan simple", W("plan", 31.7), "", 32)
tg(S, 500, "Sortir de l'esclavage de la dette", W("esclavage", 31.7), "", 32)
tg(S, 580, "Travailler et apprendre", W("apprendre", 31.7), "", 32)
tg(S, 660, "Avancer peu à peu", W("peu", 31.7), "", 32)
tg(S, 740, "Apprendre le contentement", W("contentement", 31.7), "acc", 32)
stk(S, "boussole", 1150, 240, 420, 32.4)

S = nxt(44.4)
title(S, ["Au [programme]"], 44.5, "Dans cette vidéo", hl=45.0)
tg(S, 400, "5 passages", W("cinq", 44.4, 0), "", 38)
tg(S, 470, "5 principes", W("cinq", 44.4, 1), "", 38)
tg(S, 540, "Un plan de 20 minutes", W("plan", 44.4), "acc", 38)
tg(S, 610, "5 idées fausses", W("idées", 44.4), "", 38)
tg(S, 680, "Un exemple concret", W("exemple", 44.4), "", 38)
stk(S, "liste-cinq-etapes", 1100, 240, 380, 45.0, rot=-1)

S = nxt(54.5)
title(S, ["Reste jusqu'à", "[la fin]"], 54.6, "Le principe oublié", hl=W("fin", 54.5), size=96)
tg(S, 450, "Le 5e principe : le plus oublié", W("oublie", 54.5), "", 32)
tg(S, 540, "Un plan très simple pour cette semaine", W("plan", 57.0), "acc", 30)
stk(S, "horloge-vingt-minutes", 1100, 240, 460, 55.2)

S = nxt(61.4)
title(S, ["Pas un conseil", "[personnalisé]"], 61.5, "Une précision importante", hl=W("personnalisé", 61.4), size=78)
tg(S, 450, "Ni financier, ni fiscal, ni social", W("fiscal", 61.4), "", 30)
tg(S, 540, "À adapter à ta situation", W("adaptes", 61.4), "acc", 36)
stk(S, "baton-pense", 1150, 230, 270, 62.1)
hit(W("personnalisé", 61.4), 0.8)

# ================================================================ 02 · Principe 1 : un plan simple
S = nxt(71.8)
title(S, ["Principe 1 :", "un plan [simple]"], 72.0, "Premier principe", hl=W("simple", 71.8), size=88)
tg(S, 450, "Sans plan, on subit", W("subit", 71.8), "", 36)
tg(S, 540, "Avec un plan, on avance", W("avance", 71.8), "acc", 36)
stk(S, "baton-plan-priorite", 1150, 220, 400, 72.5)

parole(78.7, "Proverbes 21.5", W("Proverbes", 78.7),
       f"« Les projets de l'homme {m(0, 'diligent')} ne mènent qu'à l'abondance, mais celui qui agit avec précipitation n'arrive qu'à la disette. »",
       82.1, 89.8, [W("diligent", 82.1)], size=52, ref_label="PROVERBES 21.5")

S = nxt(90.1)
title(S, ["Un principe", "[général]"], 90.2, "Ce que dit le verset", hl=W("général", 90.1), size=92)
tg(S, 450, "Pas une promesse de richesse", W("promet", 90.1), "", 32)
tg(S, 540, "Réfléchir, agir avec soin", W("soin", 90.1), "acc", 34)
stk(S, "baton-plan-priorite", 1150, 220, 400, 90.8)

S = nxt(98.8)
title(S, ["Tout tient sur", "une [feuille]"], 98.9, "Pas besoin de compliqué", hl=W("feuille", 98.8), size=84)
tg(S, 420, "Ce qui rentre", W("rentre", 98.8), "", 36)
tg(S, 500, "Ce qui sort", W("sort", 98.8), "", 36)
tg(S, 580, "Une seule priorité", W("priorité", 98.8), "acc", 36)
stk(S, "baton-budget", 1100, 250, 440, 99.5)

S = nxt(111.2)
title(S, ["Où va", "[mon argent] ?"], 111.3, "Le signe", hl=W("argent", 111.2), size=88)
tg(S, 450, "Réagir à chaque urgence", W("urgence", 111.2), "acc", 34)
stk(S, "baton-soucieux", 1150, 230, 300, 111.9)

S = nxt(117.3)
title(S, ["Une feuille,", "une [priorité]"], 117.4, "Ce que tu peux changer", hl=W("priorité", 117.3), size=84)
tg(S, 450, "Le mois dernier : rentré, sorti", W("dernier", 117.3), "", 32)
tg(S, 540, "Une seule suffit pour commencer", W("suffit", 117.3), "acc", 32)
stk(S, "carnet-depenses", 1100, 250, 400, 118.0)

# ================================================================ 03 · Principe 2 : la dette
S = nxt(126.2)
title(S, ["Principe 2 :", "sortir de la [dette]"], 126.5, "Deuxième principe", hl=W("esclavage", 126.2), size=84)
tg(S, 450, "Une aide qui devient un poids", W("poids", 126.2), "acc", 32)
stk(S, "chaine-cassee", 1100, 250, 440, 126.9)

parole(133.8, "Proverbes 22.7", W("Proverbes", 133.8),
       f"« Le riche domine sur les pauvres, et celui qui emprunte est {m(0, 'l\'esclave de celui qui prête')}. »",
       137.4, 142.2, [W("esclave", 137.4)], size=56, ref_label="PROVERBES 22.7")

S = nxt(142.5)
title(S, ["Tout emprunt n'est", "pas un [péché]"], 142.6, "Ce que dit le verset", hl=W("péché", 142.5), size=76)
tg(S, 450, "Une réalité : moins de liberté", W("liberté", 142.5), "", 32)
tg(S, 540, "Chaque remboursement : moins pour construire", W("construire", 142.5), "acc", 26)
stk(S, "balance-juste-coche", 1100, 260, 440, 143.2)

S = nxt(153.7)
title(S, ["Emprunter moins,", "rembourser [peu à peu]"], 153.8, "Un objectif simple", hl=W("peu", 156.0), size=72)
tg(S, 450, "Commencer par ce qui coûte le plus cher", W("cher", 153.7), "", 28)
tg(S, 540, "Pas besoin d'aller vite", W("vite", 153.7), "acc", 34)
stk(S, "baton-rembourse-dette-maillon", 1150, 220, 340, 154.4)

S = nxt(166.7)
title(S, ["Un crédit pour", "[payer] un crédit"], 166.8, "Le signe", hl=W("payer", 166.7), size=80)
tg(S, 450, "Emprunter pour finir le mois", W("finir", 166.7), "acc", 32)
stk(S, "carte-chaine", 1100, 250, 440, 167.4)

S = nxt(171.3)
title(S, ["Rembourser", "[une dette] d'abord"], 171.4, "Ce que tu peux changer", hl=W("dettes", 171.3), size=76)
tg(S, 450, "Lister, de la plus petite à la plus grande", W("petite", 171.3), "", 28)
tg(S, 540, "Payer le minimum pour les autres", W("minimum", 171.3), "acc", 30)
stk(S, "baton-rembourse-dette-maillon", 1150, 220, 340, 172.0)

S = nxt(182.7)
title(S, ["Si cette vidéo", "t'[aide]…"], 182.8, "Un instant", hl=W("aide", 182.7))
tg(S, 450, "Abonne-toi", W("abonne", 182.7) + 0.2, "acc", 72)
tg(S, 600, "Chaque semaine, un principe biblique simple", W("chaque", 186.5) + 0.2, "", 34)
stk(S, "croix-verte", 1200, 280, 260, 183.4, rot=-3)
stk(S, "baton-lit-livre", 1520, 300, 300, 183.8, rot=2)
bw("Abonne-toi", W("abonne", 182.7) + 0.4, 1.0)

# ================================================================ 04 · Principe 3 : travailler et apprendre
S = nxt(191.4)
title(S, ["Principe 3 :", "travailler et [apprendre]"], 191.7, "Troisième principe", hl=W("apprendre", 191.4), size=72)
tg(S, 450, "La stabilité se construit avec des compétences", W("compétences", 191.4), "acc", 26)
stk(S, "baton-etudie-competence", 1100, 250, 440, 192.1)

parole(197.5, "Proverbes 14.23", W("Proverbes", 197.5),
       f"« Tout travail {m(0, 'procure l\'abondance')}, mais les paroles en l'air ne mènent qu'à la disette. »",
       200.9, 205.6, [W("procure", 200.9)], size=56, ref_label="PROVERBES 14.23")

S = nxt(205.9)
title(S, ["Le travail [réel],", "régulier et soigné"], 205.9, "Ce que dit le verset", hl=W("réel", 205.9), size=72)
tg(S, 450, "Plus que les belles paroles", W("paroles", 208.0), "", 32)
tg(S, 540, "Pas ceux qui manquent : pas assez", W("manquent", 205.9), "acc", 28)
stk(S, "baton-travail-soigne", 1100, 250, 440, 206.6)

S = nxt(219.8)
title(S, ["Une compétence", "[utile]"], 219.9, "Le travail sur soi", hl=W("utile", 219.8), size=88)
tg(S, 420, "Une formation courte", W("formation", 219.8), "", 34)
tg(S, 500, "Apprendre auprès de quelqu'un", W("quelqu", 219.8), "", 32)
tg(S, 580, "Personne ne peut te la retirer", W("retirer", 219.8), "acc", 32)
stk(S, "baton-apprend-livre-outils", 1100, 250, 440, 220.5)

S = nxt(230.6)
title(S, ["Toujours la [même chose]"], 230.7, "Le signe", hl=W("même", 230.6), size=84)
tg(S, 450, "Sans te demander comment progresser", W("progresser", 230.6), "acc", 30)
stk(S, "baton-attend", 1150, 230, 300, 231.3)

S = nxt(235.3)
title(S, ["Une [heure] par semaine"], 235.4, "Ce que tu peux changer", hl=W("heure", 235.3), size=88)
tg(S, 450, "Une compétence utile dans ton domaine", W("domaine", 235.3), "", 30)
tg(S, 540, "Demander conseil à celui qui a fait le chemin", W("chemin", 235.3), "acc", 26)
stk(S, "baton-formation-courte", 1150, 220, 340, 236.0)

# ================================================================ 05 · Principe 4 : peu à peu
S = nxt(244.9)
title(S, ["Principe 4 :", "avancer [peu à peu]"], 245.2, "Quatrième principe", hl=W("petit", 244.9), size=84)
tg(S, 450, "La stabilité se construit petit à petit", W("petit", 244.9), "acc", 28)
stk(S, "marcheur-montagne-sentier", 1100, 250, 540, 245.6)

parole(250.2, "Proverbes 13.11", W("Proverbes", 250.2),
       f"« La richesse mal acquise diminue, mais celui qui {m(0, 'amasse peu à peu')} l'augmente. »",
       253.5, 259.0, [W("amasse", 253.5)], size=56, ref_label="PROVERBES 13.11")

S = nxt(259.3)
title(S, ["Les gains rapides :", "souvent des [pièges]"], 259.4, "Ce que dit le verset", hl=W("pièges", 259.3), size=72)
tg(S, 450, "Disparaissent aussi vite que venus", W("venus", 259.3), "", 30)
tg(S, 540, "Le petit effort régulier tient", W("tient", 259.3), "acc", 32)
stk(S, "baton-appat-brillant", 1100, 250, 440, 260.0)

S = nxt(271.2)
title(S, ["Une [réserve]", "pour les imprévus"], 271.3, "Deux effets", hl=W("réserve", 271.2), size=80)
tg(S, 450, "Ne pas retomber dans la dette", W("retomber", 271.2), "", 32)
tg(S, 540, "Choisir au lieu de subir", W("subir", 271.2), "acc", 34)
stk(S, "bocal-reserve", 1150, 240, 330, 271.9)

S = nxt(283.8)
title(S, ["Rêver d'un [gain rapide]"], 283.9, "Le signe", hl=W("gain", 283.8), size=84)
tg(S, 450, "Un coup de chance, une offre miracle", W("miracle", 283.8), "acc", 30)
stk(S, "baton-tente-promo", 1100, 250, 440, 284.5)

S = nxt(289.8)
title(S, ["Un petit montant", "chaque [semaine]"], 289.9, "Ce que tu peux changer", hl=W("semaine", 289.8), size=80)
tg(S, 450, "Dès que l'argent arrive", W("arrive", 289.8), "", 36)
tg(S, 540, "La régularité compte plus que le montant", W("régularité", 289.8), "acc", 28)
stk(S, "baton-petit-montant-hebdo", 1150, 230, 380, 290.5)

# ================================================================ 06 · Principe 5 : contentement
S = nxt(298.7)
title(S, ["Principe 5 :", "le [contentement]"], 299.0, "Celui qu'on oublie le plus", hl=W("contentement", 298.7), size=84)
stk(S, "baton-merci-fenetre-soir", 1100, 230, 440, 299.4)

parole(303.5, "1 Timothée 6.6", W("Timothée", 303.5),
       f"« C'est, en effet, une grande source de gain que {m(0, 'la piété avec le contentement')}. »",
       307.2, 311.7, [W("piété", 307.2)], size=56, ref_label="1 TIMOTHÉE 6.6")

S = nxt(312.0)
title(S, ["Pas de la", "[résignation]"], 312.1, "Ce que n'est pas le contentement", hl=W("résignation", 312.0), size=92)
tg(S, 450, "La paix de celui qui sait sa valeur", W("valeur", 312.0), "", 30)
tg(S, 540, "Remercier, tout en avançant", W("remercie", 312.0), "acc", 34)
stk(S, "baton-content-simple", 1100, 250, 400, 312.7)

S = nxt(322.6)
title(S, ["Se comparer", "sans [cesse]"], 322.7, "Sans contentement", hl=W("cesse", 322.6), size=88)
tg(S, 450, "Chaque progrès paraît insuffisant", W("insuffisant", 322.6), "", 30)
tg(S, 540, "Avec lui : fidèle dans les petites choses", W("fidèle", 322.6), "acc", 28)
stk(S, "baton-compare-maison", 1050, 260, 560, 323.3)

S = nxt(333.2)
title(S, ["Te [comparer]", "tout le temps"], 333.3, "Le signe", hl=W("compares", 333.2), size=84)
tg(S, 450, "Du mal à remercier", W("remercier", 333.2), "acc", 36)
stk(S, "baton-envieux-telephone", 1150, 230, 320, 333.9)

S = nxt(338.1)
title(S, ["Chaque soir,", "une [chose]"], 338.2, "Ce que tu peux changer", hl=W("chose", 338.1), size=88)
tg(S, 450, "Remercier Dieu", W("remercies", 338.1), "", 36)
tg(S, 540, "Voir ce qui est déjà donné", W("donné", 338.1), "acc", 32)
stk(S, "baton-gratitude-carnet", 1100, 250, 400, 338.8)

# ================================================================ 07 · Plan de 20 minutes
S = nxt(346.4)
title(S, ["Le plan de", "[20 minutes]"], 346.5, "Passons à la pratique", hl=W("vingt", 346.4), size=96)
tg(S, 450, "Ce que je t'ai promis", W("promis", 346.4), "", 38)
tg(S, 540, "Une feuille, trois étapes", W("feuille", 346.4), "acc", 36)
stk(S, "horloge-vingt-minutes", 1100, 240, 460, 347.1)

S = nxt(352.3)
title(S, ["Étape 1 :", "[rentré], sorti"], 352.4, "5 minutes", hl=W("rentré", 352.3), size=88)
tg(S, 450, "Le mois dernier", W("dernier", 352.3), "", 36)
tg(S, 540, "Pas de jugement, juste des faits", W("faits", 352.3), "acc", 32)
stk(S, "carnet-depenses", 1100, 250, 400, 353.0)

S = nxt(358.6)
title(S, ["Étape 2 :", "trois [actions]"], 358.7, "10 minutes", hl=W("actions", 358.6), size=88)
tg(S, 420, "Rembourser une dette en priorité", W("dette", 358.6), "", 30)
tg(S, 500, "Un petit montant chaque semaine", W("semaine", 358.6), "", 30)
tg(S, 580, "Une compétence à apprendre", W("compétence", 358.6), "acc", 32)
stk(S, "baton-trois-actions", 1100, 250, 440, 359.3)

S = nxt(368.9)
title(S, ["Étape 3 :", "[prier] et noter"], 369.0, "5 minutes", hl=W("prie", 368.9), size=88)
tg(S, 450, "Remettre ta situation à Dieu", W("remettant", 368.9), "", 32)
tg(S, 540, "Une date dans un mois", W("mois", 368.9), "acc", 36)
stk(S, "calendrier-un-mois-point", 1100, 260, 420, 369.6)

S = nxt(375.6)
title(S, ["En [couple],", "ensemble"], 375.7, "Si tu es marié", hl=W("conjoint", 375.6), size=92)
tg(S, 450, "Avancer dans le même sens", W("sens", 375.6), "acc", 34)
stk(S, "couple-plan-table", 1050, 250, 520, 376.3)

# ================================================================ 08 · Idées fausses
S = nxt(379.8)
title(S, ["Cinq [idées fausses]", "à éviter"], 379.9, "Attention", hl=W("idées", 379.8), size=84)
tg(S, 450, "Elles transforment ce message en poids", W("poids", 379.8), "acc", 30)
stk(S, "drapeau-rouge", 1150, 270, 300, 380.5)

S = nxt(385.0)
title(S, ["Idée fausse 1 :", "« Pauvre = [travaille pas assez] »"], 385.1, "Non", hl=W("travaille", 387.0), size=58)
tg(S, 450, "La Bible ne dit jamais cela", W("jamais", 385.0), "", 32)
tg(S, 540, "Des circonstances qu'on ne contrôle pas", W("circonstances", 385.0), "acc", 28)
stk(S, "baton-travaille", 1100, 250, 440, 385.7)

S = nxt(396.1)
title(S, ["Idée fausse 2 :", "« Un petit montant [ne sert à rien] »"], 396.2, "Si", hl=W("sert", 396.1), size=56)
tg(S, 450, "Il crée une habitude", W("habitude", 396.1), "", 34)
tg(S, 540, "Mieux que rien face à l'imprévu", W("imprévu", 396.1), "acc", 30)
stk(S, "baton-petit-montant-hebdo", 1150, 230, 380, 396.8)

S = nxt(404.4)
title(S, ["Idée fausse 3 :", "« Il me faut un [gros gain] »"], 404.5, "Pas du tout", hl=W("gros", 404.4), size=62)
tg(S, 450, "Les gains rapides, rarement fiables", W("fiables", 404.4), "", 30)
tg(S, 540, "Le chemin le plus simple et le plus lent", W("lent", 404.4), "acc", 28)
stk(S, "baton-mefie-gain-rapide", 1050, 250, 500, 405.1)

S = nxt(415.0)
title(S, ["Idée fausse 4 :", "« Fidèle = [riche] »"], 415.1, "La Bible ne promet pas cela", hl=W("riche", 417.0), size=72)
tg(S, 450, "Dieu est fidèle et prend soin de nous", W("soin", 415.0), "", 28)
tg(S, 540, "Pas : nous deviendrons riches", W("deviendrons", 415.0), "acc", 30)
stk(S, "baton-pense", 1150, 230, 270, 415.7)

S = nxt(426.4)
title(S, ["Idée fausse 5 :", "« Content = [ne plus avancer] »"], 426.5, "Non", hl=W("avancer", 426.4), size=60)
tg(S, 450, "Le contentement donne la paix", W("paix", 426.4), "", 34)
tg(S, 540, "L'effort donne le mouvement", W("mouvement", 426.4), "acc", 34)
stk(S, "marcheur-montagne-sentier", 1100, 250, 540, 427.1)

S = nxt(435.1)
title(S, ["Situation [urgente] ?"], 435.2, "Une précision importante", hl=W("urgente", 435.1), size=92)
tg(S, 430, "Un loyer impayé, des dettes", W("loyer", 435.1), "", 32)
tg(S, 510, "Un conseiller en budget", W("conseiller", 435.1), "", 34)
tg(S, 590, "Une association : sans honte", W("honte", 435.1), "acc", 34)
stk(S, "couple-conseiller-table", 1050, 250, 560, 435.8)

S = nxt(449.5)
title(S, ["Pense à un", "[marcheur]"], 449.6, "Un long chemin de montagne", hl=W("marcheur", 449.5), size=92)
tg(S, 450, "Il ne voit pas le sommet", W("sommet", 449.5), "", 34)
tg(S, 540, "Un pas après l'autre", W("après", 452.0), "acc", 36)
stk(S, "marcheur-montagne-sentier", 1100, 250, 540, 450.2)

# ================================================================ 09 · Exemple
S = nxt(459.1)
title(S, ["Un exemple :", "Thomas et [Awa]"], 459.2, "Prenons", hl=W("Awa", 459.1), size=84)
tg(S, 450, "Ils travaillent tous les deux", W("deux", 459.1), "", 32)
tg(S, 540, "La fin du mois, toujours difficile", W("difficile", 459.1), "acc", 30)
stk(S, "couple-fin-mois-table", 1050, 250, 540, 459.8)

S = nxt(468.3)
title(S, ["Un soir :", "le [plan]"], 468.4, "20 minutes", hl=W("plan", 468.3), size=92)
tg(S, 450, "Ce qui rentre, ce qui sort", W("sort", 468.3), "", 34)
tg(S, 540, "Des petites dépenses oubliées", W("oubliées", 468.3), "acc", 32)
stk(S, "couple-plan-table", 1050, 250, 520, 469.0)

S = nxt(477.3)
title(S, ["Trois [actions]"], 477.4, "Ce qu'ils choisissent", hl=W("actions", 477.3), size=96)
tg(S, 420, "Rembourser le petit crédit", W("crédit", 477.3), "", 32)
tg(S, 500, "Un petit montant chaque semaine", W("semaine", 477.3), "", 32)
tg(S, 580, "Une courte formation pour Thomas", W("formation", 477.3), "acc", 30)
stk(S, "baton-trois-actions", 1100, 250, 440, 478.0)

S = nxt(487.8)
title(S, ["Plus [calme]"], 487.9, "Quelques mois plus tard", hl=W("calme", 487.8), size=100)
tg(S, 450, "Le crédit est presque terminé", W("terminé", 487.8), "", 32)
tg(S, 540, "Une petite réserve existe", W("réserve", 487.8), "acc", 34)
stk(S, "couple-petit-credit-presque-fini", 1100, 260, 480, 488.5)

S = nxt(496.2)
title(S, ["Ce qu'ils n'ont", "[pas fait]"], 496.3, "Remarque", hl=W("fait", 496.2), size=84)
tg(S, 420, "Pas de gain miracle", W("miracle", 496.2), "", 34)
tg(S, 500, "Pas de décision brusque", W("brusque", 496.2), "", 34)
tg(S, 580, "Pas de comparaison", W("comparaison", 496.2), "acc", 34)
stk(S, "couple-prie-ensemble", 1050, 250, 520, 496.9)

S = nxt(506.1)
title(S, ["Un [exemple],", "pas un témoignage"], 506.2, "À retenir", hl=W("exemple", 506.1), size=78)
tg(S, 450, "Aucune méthode ne garantit un résultat", W("garantit", 506.1), "acc", 30)
stk(S, "colombe", 1100, 280, 300, 506.8, rot=3)

# ================================================================ 10 · Récapitulatif et action
S = nxt(513.3)
title(S, ["L'[essentiel]"], 513.4, "Retenons", hl=513.7, size=96)
stk(S, "livre-croix-ouvert", 1050, 300, 420, 513.5, rot=-3)

S = nxt(515.0)
title(S, ["Cinq [principes]"], 515.1, "À retenir", hl=515.6, size=96)
tg(S, 420, "1 · Un plan simple", W("plan", 515.0), "", 30)
tg(S, 500, "2 · Sortir de l'esclavage de la dette", W("esclavage", 515.0), "", 30)
tg(S, 580, "3 · Travailler et apprendre", W("apprendre", 515.0), "", 30)
tg(S, 660, "4 · Avancer peu à peu", W("avancer", 515.0), "", 30)
tg(S, 740, "5 · Apprendre le contentement", W("contentement", 515.0), "acc", 30)
stk(S, "liste-cinq-etapes", 1250, 260, 400, 515.7, rot=-1)

S = nxt(526.1)
title(S, ["Cinq principes,", "cinq [passages]"], 526.2, "Rappel", hl=W("passage", 526.1), size=84)
tg(S, 420, "Le projet de l'homme diligent", W("diligent", 526.1), "", 30)
tg(S, 500, "L'emprunteur esclave", W("emprunteur", 526.1), "", 30)
tg(S, 580, "Le travail qui procure l'abondance", W("travail", 526.1), "", 30)
tg(S, 660, "La richesse amassée peu à peu", W("amassée", 526.1), "", 30)
tg(S, 740, "La piété avec le contentement", W("piété", 526.1), "acc", 30)
stk(S, "couple-lit-bible", 1200, 260, 520, 526.8)

S = nxt(536.7)
title(S, ["Simple,", "avec [constance]"], 536.8, "Aucune ne demande de gros moyens", hl=W("constance", 536.7), size=88)
tg(S, 450, "Un peu de courage", W("courage", 536.7), "", 36)
tg(S, 540, "Un peu de constance", W("constance", 536.7), "acc", 36)
stk(S, "baton-patient-calme", 1100, 260, 380, 537.4)

S = nxt(543.9)
title(S, ["Cette semaine :", "le [plan]"], 544.0, "Ton action", hl=W("plan", 543.9), size=90)
tg(S, 440, "Ce qui rentre, ce qui sort", W("sort", 543.9), "", 32)
tg(S, 520, "Trois actions", W("actions", 543.9), "", 36)
tg(S, 600, "Une date dans un mois", W("mois", 543.9), "acc", 36)
stk(S, "horloge-vingt-minutes", 1050, 250, 440, 544.6)

S = nxt(550.6)
title(S, ["Quel principe", "te manque le [plus] ?"], 550.7, "Et toi", hl=W("manque", 550.6), size=76)
stk(S, "baton-pense", 1150, 230, 260, 551.3)
cta = put(S, 80, 470, '<svg viewBox="0 0 120 100"><path d="M10 12 h100 a8 8 0 0 1 8 8 v46 a8 8 0 0 1 -8 8 h-58 l-22 20 v-20 h-20 a8 8 0 0 1 -8 -8 v-46 a8 8 0 0 1 8 -8 z"/></svg>Réponds en commentaire', "cta")
blur_in(cta, W("commentaire", 550.6) - 0.6, 14)
sfx("click", W("commentaire", 550.6) - 0.6, 0.8)
tg(S, 620, "Abonne-toi", W("abonne", 557.0), "acc", 56)

cam(VOICE_END + 0.2, "all")

# ================================================================ assemble
build(
    chapters=[("01", "Introduction", 0, 71.8), ("02", "Principes 1 et 2", 71.8, 191.4), ("03", "Principes 3 à 5", 191.4, 346.4),
              ("04", "Plan et idées fausses", 346.4, 459.1), ("05", "Exemple", 459.1, 513.3), ("06", "À retenir", 513.3, DUR)],
    suppress=SUP + [(VOICE_END + 0.3, DUR)],
    endcard={"kicker": "Abonne-toi", "title": "Foi et [Finances]", "button": "S'abonner",
             "stickers": [("livre-croix-ferme", 140, 620, 320, -6), ("baton-priere", 1560, 560, 240, 4)]},
    endcard_t=VOICE_END + 0.8,
)
