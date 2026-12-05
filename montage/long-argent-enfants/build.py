"""Vidéo longue « Comment enseigner l'argent à ses enfants selon la Bible » — style 02 en 16:9, ~10 min.
5 passages (séquence « Parole » identique), appel à s'abonner au milieu, plan de 20 minutes, 5 idées fausses, exemple (Mathieu et Léa), récapitulatif.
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

THEME = {"brand": "Foi et Finances", "title": "Foi et Finances - Enseigner l'argent à ses enfants selon la Bible", "lang": "fr"}
COLS, ROWS = 10, 9
VOICE_END = 554.4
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
title(S, ["L'argent [expliqué]", "aux enfants"], 0.1, "Un monde où l'argent est partout", hl=W("argent", 0.0, 1), size=88)
tg(S, 450, "Dans les écrans, les magasins", W("magasins", 0.0), "", 36)
tg(S, 540, "Sans en avoir peur ni en faire une idole", W("idole", 0.0), "acc", 32)
stk(S, "parent-enfant-courses", 1050, 220, 500, 0.6)

S = nxt(18.1)
title(S, ["Pas pour te", "[culpabiliser]"], 18.2, "Une chose très importante", hl=W("culpabiliser", 18.1), size=88)
tg(S, 450, "Personne ne te l'a appris ? Aucune honte", W("honte", 18.1), "", 30)
tg(S, 540, "Tu apprends en même temps qu'eux", W("temps", 24.0), "acc", 32)
stk(S, "baton-serein", 1100, 260, 300, 18.8)

S = nxt(31.0)
title(S, ["Des [repères]", "solides"], 31.1, "Pas de mode d'emploi", hl=W("repères", 31.0), size=96)
tg(S, 430, "Commencer tôt", W("commencer", 31.0), "", 36)
tg(S, 510, "En parler à la maison", W("maison", 31.0), "", 36)
tg(S, 590, "Patienter, donner", W("donner", 31.0), "", 36)
tg(S, 670, "Être fidèle dans les petites choses", W("fidèle", 31.0), "acc", 32)
stk(S, "boussole", 1100, 240, 420, 31.7)

S = nxt(45.2)
title(S, ["Au [programme]"], 45.3, "Dans cette vidéo", hl=45.9)
tg(S, 420, "5 passages", W("cinq", 45.2, 0), "", 40)
tg(S, 500, "5 principes pour tes enfants", W("cinq", 45.2, 1), "", 38)
tg(S, 580, "Un plan de 20 minutes en famille", W("plan", 45.2), "acc", 36)
stk(S, "liste-cinq-etapes", 1100, 240, 380, 45.9, rot=-1)

S = nxt(56.2)
title(S, ["Reste jusqu'à", "[la fin]"], 56.3, "Le plus oublié", hl=W("fin", 56.2), size=96)
tg(S, 450, "Le 5e principe : le plus oublié", W("oublient", 56.2), "", 34)
tg(S, 540, "Un plan simple pour cette semaine", W("plan", 60.0), "acc", 34)
stk(S, "horloge-vingt-minutes", 1100, 240, 460, 56.9)

S = nxt(63.5)
title(S, ["Pas un conseil", "[personnalisé]"], 63.6, "Une précision importante", hl=W("personnalisé", 63.5), size=78)
tg(S, 450, "Une réflexion biblique générale", W("réflexion", 63.5), "", 36)
tg(S, 540, "À adapter à l'âge de tes enfants", W("âge", 63.5), "acc", 34)
stk(S, "baton-pense", 1150, 230, 270, 64.2)
hit(W("personnalisé", 63.5), 0.8)

# ================================================================ 02 · Principe 1 : commencer tôt
S = nxt(74.2)
title(S, ["Principe 1 :", "commencer [tôt]"], 74.5, "Premier principe", hl=W("tôt", 75.0), size=88)
tg(S, 450, "Ils apprennent avant qu'on explique", W("avant", 75.0), "acc", 32)
stk(S, "parent-explique-enfant-caisse", 1050, 250, 520, 75.7)

parole(80.4, "Proverbes 22.6", W("Proverbes", 80.4),
       f"« Instruis l'enfant {m(0, 'selon la voie qu\'il doit suivre')} ; et quand il sera vieux, il ne s'en détournera pas. »",
       83.9, 89.8, [W("voie", 83.9)], size=50, ref_label="PROVERBES 22.6")

S = nxt(90.1)
title(S, ["Un principe de", "[sagesse]"], 90.2, "Pas une garantie", hl=W("sagesse", 90.1), size=88)
tg(S, 450, "Ce qu'on met en place tôt laisse des traces", W("traces", 90.1), "", 30)
tg(S, 540, "Et l'argent en fait partie", W("partie", 90.1), "acc", 34)
stk(S, "plante-arrosoir", 1100, 250, 420, 90.8)

S = nxt(98.2)
title(S, ["Des notions", "[simples]"], 98.3, "Pas besoin de comprendre les taux", hl=W("simples", 98.2) if False else 99.0, size=96)
tg(S, 430, "On ne peut pas tout acheter", W("acheter", 98.2), "", 34)
tg(S, 510, "Un achat se prépare", W("prépare", 98.2), "", 34)
tg(S, 590, "L'argent vient d'un travail", W("travail", 98.2), "acc", 34)
stk(S, "enfant-tirelire", 1100, 260, 340, 98.9)

S = nxt(108.3)
title(S, ["Tu cèdes pour", "[la paix]"], 108.4, "Le signe", hl=W("paix", 108.3), size=88)
tg(S, 450, "Réclamer en caisse", W("caisse", 108.3), "", 34)
tg(S, 540, "Il suffit d'insister", W("insister", 108.3), "acc", 36)
stk(S, "drapeau-rouge", 1150, 270, 300, 109.0)

S = nxt(116.8)
title(S, ["Une explication,", "[pas un sermon]"], 116.9, "Ce que tu peux changer", hl=W("sermon", 116.8), size=80)
tg(S, 450, "Une petite situation de la semaine", W("situation", 116.8), "", 32)
tg(S, 540, "Pourquoi oui, pourquoi non", W("calmement", 116.8), "acc", 34)
stk(S, "parent-explique-enfant-caisse", 1050, 250, 520, 117.5)

# ================================================================ 03 · Principe 2 : en parler à la maison
S = nxt(128.9)
title(S, ["Principe 2 :", "en parler à la [maison]"], 129.2, "Deuxième principe", hl=W("maison", 128.9), size=76)
tg(S, 450, "Dans la vie de tous les jours", W("jours", 128.9), "acc", 32)
stk(S, "famille-table-conversation", 1050, 250, 540, 129.6)

parole(135.4, "Deutéronome 6.6-7", W("Deutéronome", 135.4),
       f"« Tu les inculqueras à tes enfants, et tu {m(0, 'en parleras')} quand tu seras dans ta maison, quand tu iras en voyage, quand tu te coucheras et quand tu te lèveras. »",
       140.2, 148.2, [W("parleras", 140.2)], size=46, ref_label="DEUTÉRONOME 6.6-7")

S = nxt(148.4)
title(S, ["Au fil des", "[moments]"], 148.5, "Une méthode", hl=W("moments", 148.4), size=96)
tg(S, 430, "À table", W("table", 148.4), "", 36)
tg(S, 510, "En voiture", W("voiture", 148.4), "", 36)
tg(S, 590, "Au moment des courses", W("courses", 148.4), "acc", 36)
stk(S, "couple-lit-bible", 1100, 250, 500, 149.1)

S = nxt(158.6)
title(S, ["Ils regardent", "ce que tu [fais]"], 158.7, "Plus que ce que tu dis", hl=W("fais", 158.6, 1), size=84)
tg(S, 450, "Devant une facture", W("facture", 158.6), "", 34)
tg(S, 540, "À propos de ton travail", W("travail", 158.6), "", 34)
tg(S, 630, "Avec l'argent des autres", W("autres", 158.6), "acc", 34)
stk(S, "parent-enfant-courses", 1050, 250, 500, 159.3)

S = nxt(168.4)
title(S, ["Un sujet [évité]", "ou soupiré"], 168.5, "Le signe", hl=W("évite", 168.4), size=88)
tg(S, 450, "Ils en déduisent : c'est inquiétant", W("inquiétant", 168.4), "acc", 32)
stk(S, "baton-nuage-inquiet", 1150, 200, 270, 169.1)

S = nxt(176.6)
title(S, ["Dis-le à [voix haute]"], 176.7, "Ce que tu peux changer", hl=W("voix", 176.6), size=90)
tg(S, 440, "Je compare", W("compare", 176.6), "", 36)
tg(S, 520, "Je prends le plus utile", W("utile", 176.6), "", 36)
tg(S, 600, "On n'en a pas besoin", W("besoin", 176.6), "acc", 36)
stk(S, "parent-enfant-courses", 1050, 250, 500, 177.3)

S = nxt(187.4)
title(S, ["Si cette vidéo", "t'[aide]…"], 187.5, "Un instant", hl=W("aide", 187.4))
tg(S, 450, "Abonne-toi", W("abonne", 187.4) + 0.2, "acc", 72)
tg(S, 600, "Chaque semaine, un principe biblique simple", W("chaque", 191.4) + 0.2, "", 34)
stk(S, "croix-verte", 1200, 280, 260, 188.1, rot=-3)
stk(S, "baton-lit-livre", 1520, 300, 300, 188.5, rot=2)
bw("Abonne-toi", W("abonne", 187.4) + 0.4, 1.0)

# ================================================================ 04 · Principe 3 : patienter
S = nxt(196.4)
title(S, ["Principe 3 :", "apprendre à [patienter]"], 196.7, "Troisième principe", hl=W("patienter", 196.4), size=76)
tg(S, 450, "Mettre de côté, peu à peu", W("peu", 196.4), "", 34)
tg(S, 540, "Pour un objectif précis", W("objectif", 196.4), "acc", 34)
stk(S, "enfant-bocal-objectif", 1100, 220, 440, 197.1)

parole(202.4, "Proverbes 13.11", W("Proverbes", 202.4),
       f"« La richesse mal acquise diminue, mais celui qui {m(0, 'amasse peu à peu')} l'augmente. »",
       206.5, 211.2, [W("amasse", 206.4)], size=56, ref_label="PROVERBES 13.11")

S = nxt(211.5)
title(S, ["Pas de gains rapides,", "de [petits pas]"], 211.6, "Ce que dit le verset", hl=W("petits", 211.5), size=72)
tg(S, 450, "Exactement ce qu'un enfant comprend", W("comprendre", 211.5), "acc", 30)
stk(S, "bocal-fourmi", 1100, 250, 400, 212.2)

S = nxt(219.5)
title(S, ["Tout en [un clic]"], 219.6, "Attendre : un apprentissage rare", hl=W("clic", 219.5), size=96)
tg(S, 440, "Semaine après semaine", W("semaine", 219.5), "", 34)
tg(S, 520, "Acheter lui-même son jouet", W("jouet", 219.5), "", 34)
tg(S, 600, "La fierté d'avoir tenu", W("fierté", 219.5), "acc", 36)
stk(S, "sablier-calendrier", 1100, 250, 420, 220.2)

S = nxt(233.3)
title(S, ["Tout, [tout de suite]"], 233.4, "Le signe", hl=W("suite", 233.3), size=92)
tg(S, 450, "Avant que l'envie mûrisse", W("envie", 233.3), "acc", 34)
stk(S, "baton-presse", 1100, 250, 340, 234.0)

S = nxt(239.2)
title(S, ["Un objectif [simple]"], 239.3, "Ce que tu peux changer", hl=W("simple", 239.2), size=96)
tg(S, 450, "Laisse-le l'atteindre lui-même", W("lui-même", 239.2), "", 34)
tg(S, 540, "Ne le rattrape pas au dernier moment", W("rattrape", 239.2), "acc", 30)
stk(S, "enfant-bocal-objectif", 1100, 220, 440, 239.9)

# ================================================================ 05 · Principe 4 : donner
S = nxt(248.7)
title(S, ["Principe 4 :", "apprendre à [donner]"], 249.0, "Celui qui protège le cœur", hl=W("donner", 248.7), size=80)
tg(S, 450, "L'argent n'est pas fait pour être gardé", W("gardé", 248.7), "acc", 30)
stk(S, "enfant-donne-voisin", 1100, 250, 440, 249.4)

parole(256.7, "Actes 20.35", W("Actes", 256.7),
       f"« Il y a plus de bonheur à {m(0, 'donner')} qu'à recevoir. »",
       260.1, 262.9, [W("donner", 260.1)], size=64, ref_label="ACTES 20.35")

S = nxt(263.2)
title(S, ["Une phrase", "à [vivre]"], 263.3, "Une parole de Jésus", hl=W("vivre", 263.2), size=96)
tg(S, 450, "Pas seulement à répéter", W("répéter", 263.2), "", 34)
tg(S, 540, "La joie d'offrir, par lui-même", W("joie", 263.2), "acc", 34)
stk(S, "main-petit-don", 1100, 250, 420, 263.9)

S = nxt(271.1)
title(S, ["Un petit [geste]", "suffit"], 271.2, "Son choix", hl=W("geste", 271.1), size=88)
tg(S, 430, "Une part de son argent de poche", W("poche", 271.1), "", 32)
tg(S, 510, "Pour l'église, pour quelqu'un", W("église", 271.1), "", 32)
tg(S, 590, "Il voit ce que son geste produit", W("produit", 271.1), "acc", 32)
stk(S, "enveloppe-don", 1100, 260, 340, 271.8)

S = nxt(283.8)
title(S, ["Donner [en cachette],", "toujours"], 283.9, "Le signe", hl=W("cachette", 283.8), size=80)
tg(S, 450, "Tes enfants ne le comprennent pas", W("comprendre", 288.0), "acc", 32)
stk(S, "baton-soucieux", 1150, 230, 280, 284.5)

S = nxt(289.9)
title(S, ["Il choisit,", "il [remet]"], 290.0, "Ce que tu peux changer", hl=W("remettre", 289.9), size=92)
tg(S, 450, "Une petite part à donner", W("part", 289.9), "", 34)
tg(S, 540, "Parlez de ce que cela lui a fait", W("fait", 294.0), "acc", 32)
stk(S, "enfant-donne-voisin", 1100, 250, 440, 290.6)

# ================================================================ 06 · Principe 5 : fidèle
S = nxt(299.1)
title(S, ["Principe 5 :", "fidèle dans les [petites choses]"], 299.4, "Le plus oublié", hl=W("fidèle", 299.1), size=64)
tg(S, 450, "Celui que les parents oublient le plus", W("oublient", 299.1), "acc", 30)
stk(S, "enfant-rend-monnaie", 1100, 250, 440, 299.8)

parole(305.1, "Luc 16.10", W("Luc", 305.1),
       f"« Celui qui est {m(0, 'fidèle dans les moindres choses')} l'est aussi dans les grandes, et celui qui est injuste dans les moindres choses l'est aussi dans les grandes. »",
       309.0, 316.8, [W("fidèle", 309.0)], size=46, ref_label="LUC 16.10")

S = nxt(317.1)
title(S, ["Le petit prépare", "le [grand]"], 317.2, "Ce que dit Jésus", hl=W("grand", 317.1), size=88)
tg(S, 450, "Ce qu'on gère en petit", W("petit", 317.1), "", 34)
tg(S, 540, "Prépare ce qu'on gérera en grand", W("grand", 320.0), "acc", 32)
stk(S, "balance-juste-coche", 1100, 250, 440, 317.8)

S = nxt(324.9)
title(S, ["Rendre la [monnaie]"], 325.0, "Apprendre l'intégrité", hl=W("monnaie", 324.9), size=96)
tg(S, 450, "Garder sa parole", W("parole", 324.9), "", 36)
tg(S, 540, "Une petite somme bien gérée", W("somme", 324.9), "acc", 34)
stk(S, "enfant-rend-monnaie", 1100, 250, 440, 325.6)

S = nxt(332.6)
title(S, ["Se tromper", "[à petite échelle]"], 332.7, "Laisse-le faire", hl=W("échelle", 332.6), size=80)
tg(S, 450, "Tout dépensé en deux jours ?", W("jours", 332.6), "", 34)
tg(S, 540, "Ne le sauve pas", W("sauve", 332.6), "acc", 36)
stk(S, "enfant-erreur-calme", 1100, 230, 400, 333.3)

S = nxt(340.4)
title(S, ["Tu règles tout", "[à sa place]"], 340.5, "Le signe", hl=W("place", 340.4), size=88)
tg(S, 450, "Il ne ressent jamais les conséquences", W("conséquences", 340.4), "acc", 30)
stk(S, "drapeau-rouge", 1150, 270, 300, 341.1)

S = nxt(346.6)
title(S, ["Une petite somme", "[régulière]"], 346.7, "Ce que tu peux changer", hl=W("régulière", 346.6), size=84)
tg(S, 450, "Qu'il gère lui-même", W("gère", 346.6), "", 34)
tg(S, 540, "Accepte ses erreurs, sans punir", W("punir", 346.6), "acc", 32)
stk(S, "enfant-tirelire", 1100, 260, 340, 347.3)

# ================================================================ 07 · Plan de 20 minutes
S = nxt(355.1)
title(S, ["Le plan de", "[20 minutes]"], 355.2, "Passons à la pratique", hl=W("vingt", 355.1), size=96)
tg(S, 450, "Un moment calme en famille", W("calme", 358.7), "", 34)
tg(S, 540, "Trois étapes", W("étapes", 358.7), "acc", 38)
stk(S, "horloge-vingt-minutes", 1100, 240, 460, 355.8)

S = nxt(361.4)
title(S, ["Étape 1 :", "d'où vient [l'argent]"], 361.5, "5 minutes", hl=W("vient", 361.4), size=80)
tg(S, 450, "Papa et maman travaillent", W("travaillent", 361.4), "", 34)
tg(S, 540, "On paie le nécessaire", W("nécessaire", 361.4), "acc", 34)
stk(S, "famille-table-conversation", 1050, 250, 540, 362.1)

S = nxt(371.8)
title(S, ["Étape 2 :", "[trois bocaux]"], 371.9, "10 minutes", hl=W("bocaux", 371.8), size=90)
tg(S, 430, "Un pour donner", W("donner", 371.8), "", 36)
tg(S, 510, "Un pour mettre de côté", W("côté", 371.8), "", 36)
tg(S, 590, "Un pour dépenser", W("dépenser", 371.8), "acc", 36)
stk(S, "trois-bocaux", 1050, 260, 560, 372.5)

S = nxt(381.1)
title(S, ["Étape 3 :", "un [objectif]"], 381.2, "5 minutes", hl=W("objectif", 381.1), size=96)
tg(S, 450, "Écrit sur le bocal de l'épargne", W("épargne", 381.1), "", 32)
tg(S, 540, "Une prière de remerciement", W("priez", 381.1), "acc", 34)
stk(S, "famille-priere-bocaux", 1050, 260, 600, 381.8)

S = nxt(390.2)
title(S, ["En [couple],", "le même message"], 390.3, "Si tu es marié", hl=W("conjoint", 390.2), size=84)
tg(S, 450, "Un seul message pour les enfants", W("message", 390.2), "acc", 32)
stk(S, "couple-heureux", 1050, 250, 520, 390.9)

# ================================================================ 08 · Idées fausses
S = nxt(394.6)
title(S, ["Cinq [idées fausses]", "à éviter"], 394.7, "Attention", hl=W("idées", 394.6), size=84)
tg(S, 450, "Elles transforment ce message en poids", W("poids", 394.6), "acc", 30)
stk(S, "drapeau-rouge", 1150, 270, 300, 395.3)

S = nxt(399.8)
title(S, ["Idée fausse 1 :", "« Trop [petits] »"], 399.9, "Non", hl=W("petits", 399.8), size=84)
tg(S, 450, "Pas la même chose à quatre et quinze ans", W("quinze", 399.8), "", 28)
tg(S, 540, "Des mots simples, très tôt", W("simples", 399.8), "acc", 34)
stk(S, "parent-explique-enfant-caisse", 1050, 250, 520, 400.5)

S = nxt(408.5)
title(S, ["Idée fausse 2 :", "« Tout [payer] »"], 408.6, "Non plus", hl=W("payer", 408.5), size=84)
tg(S, 450, "Certaines tâches font partie de la famille", W("tâches", 408.5), "", 28)
tg(S, 540, "Le lien entre effort et argent", W("effort", 408.5), "acc", 32)
stk(S, "balance-juste-coche", 1100, 250, 440, 409.2)

S = nxt(421.4)
title(S, ["Idée fausse 3 :", "« Ils vont [s'inquiéter] »"], 421.5, "Pas forcément", hl=W("inquiéter", 421.4), size=68)
tg(S, 450, "Ils s'inquiètent de ce qu'on cache", W("cache", 421.4), "", 32)
tg(S, 540, "Parler simplement, avec calme", W("calme", 421.4), "acc", 32)
stk(S, "famille-table-conversation", 1050, 250, 540, 422.1)

S = nxt(433.4)
title(S, ["Idée fausse 4 :", "« Parent [parfait] »"], 433.5, "Non", hl=W("parfait", 433.4), size=80)
tg(S, 450, "Reconnaître ses erreurs devant eux", W("erreurs", 433.4), "", 30)
tg(S, 540, "La grâce couvre nos imperfections", W("grâce", 433.4), "acc", 30)
stk(S, "main-grace-releve", 1100, 250, 460, 434.1)

S = nxt(446.2)
title(S, ["Idée fausse 5 :", "« Ils vont [gaspiller] »"], 446.3, "Parfois, au début", hl=W("gaspiller", 446.2), size=72)
tg(S, 450, "Petite erreur tôt, grande erreur tard", W("tard", 446.2), "", 30)
tg(S, 540, "Tu es là pour en parler après", W("après", 446.2), "acc", 32)
stk(S, "enfant-erreur-calme", 1100, 230, 400, 446.9)

S = nxt(457.3)
title(S, ["Situation [urgente] ?"], 457.4, "Une précision importante", hl=W("urgente", 457.3), size=92)
tg(S, 430, "Un loyer impayé", W("loyer", 457.3), "", 34)
tg(S, 510, "Des dettes qui s'accumulent", W("accumulent", 457.3), "", 34)
tg(S, 590, "Un conseiller en budget, une association", W("association", 457.3), "acc", 30)
stk(S, "couple-conseiller-table", 1050, 250, 560, 458.0)

# ================================================================ 09 · Exemple
S = nxt(469.3)
title(S, ["Un exemple :", "[Mathieu] et Léa"], 469.4, "Prenons", hl=W("Mathieu", 469.3), size=84)
tg(S, 450, "Léa a huit ans", W("huit", 469.3), "", 36)
tg(S, 540, "Devant les rayons de jouets : la même scène", W("scène", 469.3), "acc", 28)
stk(S, "papa-fille-bocaux", 1050, 250, 540, 470.0)

S = nxt(479.4)
title(S, ["Un dimanche :", "le [plan]"], 479.5, "20 minutes", hl=W("plan", 479.4), size=92)
tg(S, 450, "D'où vient l'argent de la maison", W("maison", 479.4), "", 32)
tg(S, 540, "Trois bocaux, ensemble", W("bocaux", 479.4), "acc", 34)
stk(S, "trois-bocaux", 1050, 260, 560, 480.1)

S = nxt(489.6)
title(S, ["Léa choisit", "un [objectif]"], 489.7, "Un livre d'histoires", hl=W("objectif", 489.6), size=88)
tg(S, 450, "Une petite part à donner", W("donner", 489.6), "", 34)
tg(S, 540, "Un goûter pour les voisins âgés", W("voisins", 489.6), "acc", 32)
stk(S, "fille-livre-fiere", 1100, 220, 340, 490.3)

S = nxt(496.9)
title(S, ["Quelques semaines", "plus [tard]"], 497.0, "Un grand sourire", hl=W("tard", 496.9), size=84)
tg(S, 450, "Elle achète elle-même son livre", W("livre", 496.9), "", 34)
tg(S, 540, "Elle ne réclame plus à chaque rayon", W("rayon", 496.9), "acc", 32)
stk(S, "fille-livre-fiere", 1100, 220, 340, 497.6)

S = nxt(506.4)
title(S, ["Un [exemple],", "pas un témoignage"], 506.5, "À retenir", hl=W("exemple", 506.4), size=78)
tg(S, 450, "Aucune méthode ne garantit un résultat", W("garantit", 506.4), "acc", 30)
stk(S, "colombe", 1100, 280, 300, 507.1, rot=3)

# ================================================================ 10 · Récapitulatif et action
S = nxt(512.6)
title(S, ["L'[essentiel]"], 512.7, "Retenons", hl=513.0, size=96)
stk(S, "livre-croix-ouvert", 1050, 300, 420, 512.8, rot=-3)

S = nxt(514.5)
title(S, ["Cinq [principes]"], 514.6, "À retenir", hl=515.1, size=96)
tg(S, 420, "1 · Commencer tôt", W("tôt", 514.5), "", 30)
tg(S, 500, "2 · En parler à la maison", W("maison", 514.5), "", 30)
tg(S, 580, "3 · Apprendre à patienter", W("patienter", 514.5), "", 30)
tg(S, 660, "4 · Apprendre à donner", W("donner", 514.5), "", 30)
tg(S, 740, "5 · Être fidèle dans les petites choses", W("fidèle", 514.5), "acc", 30)
stk(S, "liste-cinq-etapes", 1250, 260, 400, 515.2, rot=-1)

S = nxt(523.5)
title(S, ["Cinq principes,", "cinq [passages]"], 523.6, "Rappel", hl=W("passage", 523.5), size=84)
tg(S, 420, "Instruire l'enfant selon sa voie", W("instruire", 523.5), "", 30)
tg(S, 500, "En parler tout au long de la journée", W("journée", 523.5), "", 30)
tg(S, 580, "Amasser peu à peu", W("amasser", 523.5), "", 30)
tg(S, 660, "Le bonheur de donner", W("bonheur", 523.5), "", 30)
tg(S, 740, "La fidélité dans les moindres choses", W("fidélité", 523.5), "acc", 30)
stk(S, "couple-lit-bible", 1200, 260, 520, 524.2)

S = nxt(533.7)
title(S, ["Simple,", "avec [présence]"], 533.8, "Aucun grand revenu requis", hl=W("présence", 533.7), size=88)
tg(S, 450, "Un peu de patience", W("patience", 533.7), "", 36)
tg(S, 540, "Un peu de présence", W("présence", 533.7), "acc", 36)
stk(S, "baton-patient-calme", 1100, 260, 380, 534.4)

S = nxt(539.4)
title(S, ["Cette semaine :", "le [plan]"], 539.5, "Ton action", hl=W("plan", 539.4), size=90)
tg(S, 440, "Trois bocaux", W("bocaux", 539.4), "", 36)
tg(S, 520, "Un objectif", W("objectif", 539.4), "", 36)
tg(S, 600, "Une prière", W("prière", 539.4), "acc", 36)
stk(S, "trois-bocaux", 1050, 260, 560, 540.1)

S = nxt(545.1)
title(S, ["Quel principe", "te manque le [plus] ?"], 545.2, "Et toi", hl=W("manque", 545.1), size=76)
stk(S, "baton-pense", 1150, 230, 260, 545.8)
cta = put(S, 80, 470, '<svg viewBox="0 0 120 100"><path d="M10 12 h100 a8 8 0 0 1 8 8 v46 a8 8 0 0 1 -8 8 h-58 l-22 20 v-20 h-20 a8 8 0 0 1 -8 -8 v-46 a8 8 0 0 1 8 -8 z"/></svg>Réponds en commentaire', "cta")
blur_in(cta, W("commentaire", 545.1) - 0.6, 14)
sfx("click", W("commentaire", 545.1) - 0.6, 0.8)
tg(S, 620, "Abonne-toi", W("abonne", 551.7), "acc", 56)

cam(VOICE_END + 0.2, "all")

# ================================================================ assemble
build(
    chapters=[("01", "Introduction", 0, 74.2), ("02", "Principes 1 et 2", 74.2, 196.4), ("03", "Principes 3 à 5", 196.4, 355.1),
              ("04", "Plan et idées fausses", 355.1, 469.3), ("05", "Exemple", 469.3, 512.6), ("06", "À retenir", 512.6, DUR)],
    suppress=SUP + [(VOICE_END + 0.3, DUR)],
    endcard={"kicker": "Abonne-toi", "title": "Foi et [Finances]", "button": "S'abonner",
             "stickers": [("livre-croix-ferme", 140, 620, 320, -6), ("baton-priere", 1560, 560, 240, 4)]},
    endcard_t=VOICE_END + 0.8,
)
