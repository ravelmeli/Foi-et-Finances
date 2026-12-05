"""Vidéo longue « Ce que la Bible dit sur les riches et les pauvres » — style 02 en 16:9, ~10 min.
5 passages (séquence « Parole » identique), appel à s'abonner au milieu, plan de 20 minutes, 5 idées fausses, exemple (Hélène et Paul), récapitulatif.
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

THEME = {"brand": "Foi et Finances", "title": "Foi et Finances - Les riches et les pauvres selon la Bible", "lang": "fr"}
COLS, ROWS = 10, 9
VOICE_END = 566.8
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
title(S, ["Riches et pauvres :", "sans [caricature]"], 0.1, "Ce que dit vraiment la Bible", hl=W("caricature", 0.0), size=84)
tg(S, 450, "« Les riches sont égoïstes »", W("égoïstes", 0.0), "", 36)
tg(S, 540, "« Les pauvres n'ont qu'à s'organiser »", W("organiser", 0.0), "acc", 32)
stk(S, "riche-pauvre-meme-dignite", 1150, 160, 360, 0.7)

S = nxt(15.3)
title(S, ["Pas une vidéo", "[politique]"], 15.4, "Une chose très importante", hl=W("politique", 15.3), size=88)
tg(S, 450, "Aucun camp, personne n'est jugé", W("camp", 15.3), "", 34)
tg(S, 540, "Richesse : pas un péché", W("péché", 15.3), "", 34)
tg(S, 630, "Pauvreté : pas une vertu", W("vertu", 15.3), "acc", 34)
stk(S, "balance-juste-coche", 1100, 260, 440, 16.0)

S = nxt(30.3)
title(S, ["Des [repères]", "solides"], 30.4, "Ce que la Bible donne", hl=W("repères", 30.3), size=96)
tg(S, 420, "La dignité de chacun", W("dignité", 30.3), "", 34)
tg(S, 500, "Le respect", W("respect", 30.3), "", 34)
tg(S, 580, "Le regard de Dieu", W("regard", 30.3), "", 34)
tg(S, 660, "L'aide sage, l'action concrète", W("concrète", 30.3), "acc", 32)
stk(S, "boussole", 1100, 240, 420, 31.0)

S = nxt(40.8)
title(S, ["Au [programme]"], 40.9, "Dans cette vidéo", hl=41.5)
tg(S, 420, "5 passages", W("cinq", 40.8, 0), "", 40)
tg(S, 500, "5 principes pour changer de regard", W("cinq", 40.8, 1), "", 34)
tg(S, 580, "Un plan de 20 minutes", W("plan", 40.8), "acc", 38)
stk(S, "liste-cinq-etapes", 1100, 240, 380, 41.5, rot=-1)

S = nxt(52.4)
title(S, ["Reste jusqu'à", "[la fin]"], 52.5, "Le plus oublié", hl=W("fin", 52.4), size=96)
tg(S, 450, "Le 5e principe : le plus oublié", W("oublie", 52.4), "", 34)
tg(S, 540, "Un plan simple pour cette semaine", W("plan", 56.0), "acc", 34)
stk(S, "horloge-vingt-minutes", 1100, 240, 460, 53.1)

S = nxt(59.9)
title(S, ["Pas un conseil", "[personnalisé]"], 60.0, "Une précision importante", hl=W("personnalisé", 59.9), size=78)
tg(S, 450, "Une réflexion biblique générale", W("réflexion", 59.9), "", 36)
tg(S, 540, "À adapter à ta situation", W("adaptes", 59.9), "acc", 38)
stk(S, "baton-pense", 1150, 230, 270, 60.6)
hit(W("personnalisé", 59.9), 0.8)

# ================================================================ 02 · Principe 1 : même dignité
S = nxt(69.5)
title(S, ["Principe 1 :", "la même [dignité]"], 69.8, "Premier principe", hl=W("dignité", 70.6), size=84)
tg(S, 450, "Le même Créateur", W("créateur", 70.6), "acc", 38)
stk(S, "riche-pauvre-meme-dignite", 1150, 160, 360, 71.2)

parole(76.4, "Proverbes 22.2", W("Proverbes", 76.4),
       f"« Le riche et le pauvre se rencontrent : c'est {m(0, 'l\'Éternel qui les a faits')} l'un et l'autre. »",
       80.7, 85.4, [W("Éternel", 80.7)], size=56, ref_label="PROVERBES 22.2")

S = nxt(85.8)
title(S, ["Chacun est créé,", "avec la même [valeur]"], 85.9, "Ce que dit le verset", hl=W("valeur", 85.8), size=76)
tg(S, 450, "Pas la même situation", W("situation", 85.8), "", 34)
tg(S, 540, "Le compte en banque ne change pas la valeur", W("banque", 85.8), "acc", 28)
stk(S, "balance-juste-coche", 1100, 260, 440, 86.5)

S = nxt(95.0)
title(S, ["Une personne n'est pas", "son [salaire]"], 95.1, "Un autre regard", hl=W("salaire", 95.0), size=76)
tg(S, 450, "Ni sa dette", W("dette", 95.0), "", 36)
tg(S, 540, "Quelqu'un que Dieu a voulu", W("voulu", 95.0), "acc", 34)
stk(S, "baton-regard-respectueux", 1100, 250, 440, 95.7)

S = nxt(106.0)
title(S, ["Jugé en", "[quelques secondes]"], 106.1, "Le signe", hl=W("secondes", 106.0), size=80)
tg(S, 450, "Vêtements, voiture, quartier", W("quartier", 106.0), "acc", 34)
stk(S, "baton-ignore-voisin", 1050, 250, 540, 106.8)

S = nxt(113.2)
title(S, ["Et si Dieu le regardait", "comme [moi] ?"], 113.3, "Ce que tu peux changer", hl=W("regardait", 113.2), size=68)
tg(S, 450, "Une seule pensée suffit", W("pensée", 113.2), "acc", 36)
stk(S, "baton-regard-respectueux", 1100, 250, 440, 113.9)

# ================================================================ 03 · Principe 2 : respecter
S = nxt(123.4)
title(S, ["Principe 2 :", "[respecter]"], 123.7, "Deuxième principe", hl=W("respecter", 123.4), size=96)
tg(S, 450, "La manière de traiter celui qui a moins", W("moins", 123.4), "acc", 30)
stk(S, "baton-regard-respectueux", 1100, 250, 440, 124.1)

parole(131.0, "Proverbes 14.31", W("Proverbes", 131.0),
       f"« Celui qui opprime le pauvre outrage celui qui l'a fait, mais celui qui a pitié de l'indigent {m(0, 'l\'honore')}. »",
       135.4, 141.9, [W("honore", 135.4)], size=50, ref_label="PROVERBES 14.31")

S = nxt(142.4)
title(S, ["Mépriser,", "c'est [offenser]"], 142.5, "Ce verset est fort", hl=W("offenser", 142.4), size=92)
tg(S, 450, "Avoir pitié : honorer Dieu", W("honorer", 142.4), "acc", 34)
stk(S, "baton-aide-ecoute", 1100, 250, 500, 143.1)

S = nxt(153.0)
title(S, ["Pas de pitié", "[de haut]"], 153.1, "Un regard de respect", hl=W("haut", 153.0), size=96)
tg(S, 450, "Écouter", W("écouter", 153.0), "", 36)
tg(S, 530, "Pas un problème : une personne", W("problème", 153.0), "acc", 32)
stk(S, "baton-regard-respectueux", 1100, 250, 440, 153.7)

S = nxt(162.7)
title(S, ["Des catégories,", "[pas des personnes]"], 162.8, "Le signe", hl=W("personnes", 162.7), size=72)
tg(S, 450, "Jamais un nom, jamais une histoire", W("histoire", 162.7), "acc", 32)
stk(S, "baton-ignore-voisin", 1050, 250, 540, 163.4)

S = nxt(173.5)
title(S, ["Comprendre", "avant de [juger]"], 173.6, "Ce que tu peux changer", hl=W("juger", 173.5), size=84)
tg(S, 450, "Demande son prénom", W("prénom", 173.5), "", 36)
tg(S, 540, "Écoute avant de juger", W("juger", 178.0), "acc", 36)
stk(S, "baton-aide-ecoute", 1100, 250, 500, 174.2)

S = nxt(182.6)
title(S, ["Si cette vidéo", "t'[aide]…"], 182.7, "Un instant", hl=W("aide", 182.6))
tg(S, 450, "Abonne-toi", W("abonne", 182.6) + 0.2, "acc", 72)
tg(S, 600, "Chaque semaine, un principe biblique simple", W("chaque", 187.0) + 0.2, "", 34)
stk(S, "croix-verte", 1200, 280, 260, 183.3, rot=-3)
stk(S, "baton-lit-livre", 1520, 300, 300, 183.7, rot=2)
bw("Abonne-toi", W("abonne", 182.6) + 0.4, 1.0)

# ================================================================ 04 · Principe 3 : pas de favoritisme
S = nxt(192.0)
title(S, ["Principe 3 :", "pas de [favoritisme]"], 192.3, "Troisième principe", hl=W("apparences", 192.0), size=76)
tg(S, 450, "Dieu ne regarde pas les apparences", W("apparences", 192.0), "acc", 30)
stk(S, "baton-ignore-voisin", 1050, 250, 540, 192.7)

parole(197.3, "Jacques 2.5", W("Jacques", 197.3),
       f"« Écoutez, mes frères bien-aimés : Dieu n'a-t-il pas choisi les pauvres aux yeux du monde, pour qu'ils soient {m(0, 'riches en la foi')}, et héritiers du royaume qu'il a promis à ceux qui l'aiment ? »",
       201.1, 208.9, [W("riches", 201.1, 0)], size=44, ref_label="JACQUES 2.5")

S = nxt(209.4)
title(S, ["La meilleure place", "à [l'apparence]"], 209.5, "Ce que Jacques rappelle", hl=W("meilleure", 209.4), size=72)
tg(S, 450, "Dieu ne juge pas ainsi", W("ainsi", 209.4), "acc", 34)
stk(S, "riche-pauvre-meme-dignite", 1150, 160, 360, 210.1)

S = nxt(218.2)
title(S, ["Ce que tu as,", "[pas ce que tu vaux]"], 218.3, "Ne pas confondre", hl=W("vaux", 218.2), size=72)
tg(S, 450, "Pauvre en argent, riche en foi", W("foi", 218.2), "", 32)
tg(S, 540, "Les pauvres ne sont pas meilleurs", W("meilleurs", 218.2), "acc", 32)
stk(S, "balance-juste-coche", 1100, 260, 440, 218.9)

S = nxt(227.5)
title(S, ["Plus d'attention", "aux [utiles]"], 227.6, "Notre tendance", hl=W("utiles", 227.5), size=84)
tg(S, 450, "À l'église, au travail, dans la rue", W("rue", 227.5), "acc", 32)
stk(S, "baton-pense", 1150, 230, 270, 228.2)

S = nxt(234.4)
title(S, ["Le nom du directeur,", "[pas celui d'un autre]"], 234.5, "Le signe", hl=W("nettoie", 234.4) - 0.2, size=68)
tg(S, 450, "À l'aise avec ceux qui réussissent", W("réussissent", 234.4), "acc", 30)
stk(S, "baton-ignore-voisin", 1050, 250, 540, 235.1)

S = nxt(242.8)
title(S, ["Parler à quelqu'un", "que tu [ignores]"], 242.9, "Ce que tu peux changer", hl=W("ignores", 242.8), size=76)
tg(S, 450, "À l'église", W("église", 246.0), "", 36)
tg(S, 530, "Au travail, dans ton immeuble", W("immeuble", 242.8), "acc", 32)
stk(S, "voisine-voisin-ages", 1000, 260, 640, 243.5)

# ================================================================ 05 · Principe 4 : aider avec sagesse
S = nxt(250.0)
title(S, ["Principe 4 :", "aider avec [sagesse]"], 250.3, "Celui qui touche le cœur", hl=W("sagesse", 250.0), size=76)
stk(S, "baton-aide-ecoute", 1100, 250, 500, 250.7)

parole(253.7, "Proverbes 19.17", W("Proverbes", 253.7),
       f"« Celui qui a pitié du pauvre {m(0, 'prête à l\'Éternel')}, qui lui rendra son bienfait. »",
       257.4, 261.5, [W("prête", 257.4)], size=58, ref_label="PROVERBES 19.17")

S = nxt(261.8)
title(S, ["Aucun geste de bonté", "n'est [oublié]"], 261.9, "Pas un marché", hl=W("oublié", 261.8), size=72)
tg(S, 450, "Pas une promesse de retour d'argent", W("promesse", 261.8), "", 30)
tg(S, 540, "Une parole de confiance", W("confiance", 261.8), "acc", 34)
stk(S, "colombe", 1100, 270, 300, 262.5, rot=3)

S = nxt(271.8)
title(S, ["Écouter [avant]", "d'agir"], 271.9, "Aider avec sagesse", hl=W("avant", 271.8), size=88)
tg(S, 430, "Un repas ? Un conseil ?", W("repas", 271.8), "", 34)
tg(S, 510, "Un coup de main ?", W("main", 271.8), "", 34)
tg(S, 590, "Une présence ?", W("présence", 271.8), "acc", 34)
stk(S, "baton-aide-ecoute", 1100, 250, 500, 272.5)

S = nxt(279.3)
title(S, ["Aider sans", "[humilier]"], 279.4, "Discrètement", hl=W("humilier", 279.3), size=96)
tg(S, 450, "Avec respect", W("respect", 279.3), "", 36)
tg(S, 540, "Sans rappeler ce qu'on a fait", W("rappeler", 279.3), "acc", 32)
stk(S, "baton-regard-respectueux", 1100, 250, 440, 280.0)

S = nxt(284.9)
title(S, ["Donner pour", "[se sentir bien]"], 285.0, "Le signe", hl=W("sentir", 284.9), size=84)
tg(S, 450, "Sans se demander si cela aide", W("aide", 284.9), "acc", 32)
stk(S, "baton-pense-preuve", 1150, 220, 280, 285.6)

S = nxt(289.3)
title(S, ["De quoi avez-vous", "[besoin] ?"], 289.4, "Ce que tu peux changer", hl=W("besoin", 289.3), size=76)
tg(S, 450, "Pose la question", W("question", 289.3), "", 36)
tg(S, 540, "Puis écoute la réponse", W("réponse", 289.3), "acc", 36)
stk(S, "baton-aide-ecoute", 1100, 250, 500, 290.0)

# ================================================================ 06 · Principe 5 : agir
S = nxt(297.1)
title(S, ["Principe 5 :", "[agir]"], 297.4, "Le plus oublié", hl=W("agir", 297.1), size=100)
tg(S, 450, "Pas seulement ressentir", W("ressentir", 297.1), "", 36)
tg(S, 540, "Celui qu'on oublie le plus", W("oublie", 297.1), "acc", 34)
stk(S, "baton-ferme-coeur-ouvre", 1100, 220, 440, 297.8)

parole(302.6, "1 Jean 3.17", W("Jean", 302.6),
       f"« Si quelqu'un possède les biens du monde, et que, voyant son frère dans le besoin, il {m(0, 'lui ferme ses entrailles')}, comment l'amour de Dieu demeure-t-il en lui ? »",
       307.1, 315.2, [W("ferme", 307.1)], size=46, ref_label="1 JEAN 3.17")

S = nxt(315.5)
title(S, ["L'amour se voit", "dans les [actes]"], 315.6, "Jean est direct", hl=W("gestes", 315.5), size=80)
tg(S, 450, "Pas seulement dans les sentiments", W("sentiments", 315.5), "", 32)
tg(S, 540, "Touché, prié… et rien fait", W("prier", 315.5), "acc", 34)
stk(S, "baton-ferme-coeur-ouvre", 1100, 220, 440, 316.2)

S = nxt(325.6)
title(S, ["Ne pas fermer", "[ton cœur]"], 325.7, "À ta mesure", hl=W("fermer", 325.6), size=92)
tg(S, 450, "Pas tout donner", W("donner", 325.6), "", 36)
tg(S, 540, "Un pas concret, à ta mesure", W("pas", 328.0), "acc", 34)
stk(S, "pont-deux-berges", 1050, 270, 580, 326.3)

S = nxt(334.7)
title(S, ["Un petit geste", "[régulier]"], 334.8, "Mieux qu'un grand élan", hl=W("régulier", 334.7), size=88)
tg(S, 450, "Un amour qui se voit", W("voit", 334.7), "acc", 34)
stk(S, "baton-ferme-coeur-ouvre", 1100, 220, 440, 335.4)

S = nxt(342.8)
title(S, ["Toujours [plus tard]"], 342.9, "Le signe", hl=W("tard", 342.8), size=96)
tg(S, 450, "« Il faudrait faire quelque chose »", W("quelque", 342.8), "acc", 32)
stk(S, "baton-nuage-inquiet", 1150, 200, 270, 343.5)

S = nxt(347.7)
title(S, ["Un seul [geste]", "cette semaine"], 347.8, "Ce que tu peux changer", hl=W("geste", 347.7), size=84)
tg(S, 450, "Un appel", W("appel", 347.7), "", 36)
tg(S, 530, "Un repas partagé", W("repas", 347.7), "", 36)
tg(S, 610, "Un service rendu", W("service", 347.7), "acc", 36)
stk(S, "baton-choisit-un-geste", 1050, 250, 480, 348.4)

# ================================================================ 07 · Plan de 20 minutes
S = nxt(355.8)
title(S, ["Le plan de", "[20 minutes]"], 355.9, "Passons à la pratique", hl=W("vingt", 355.8), size=96)
tg(S, 450, "Ce que je t'ai promis", W("promis", 355.8), "acc", 38)
stk(S, "horloge-vingt-minutes", 1100, 240, 460, 356.5)

S = nxt(361.2)
title(S, ["Étape 1 :", "[trois pensées]"], 361.3, "5 minutes", hl=W("pensées", 361.2), size=88)
tg(S, 450, "Sur les riches ou les pauvres", W("riches", 361.2), "", 34)
tg(S, 540, "Ce qui est juste, ce qui est préjugé", W("préjugé", 361.2), "acc", 30)
stk(S, "feuille-trois-pensees", 1100, 250, 380, 361.9)

S = nxt(371.0)
title(S, ["Étape 2 :", "un [geste] concret"], 371.1, "10 minutes", hl=W("geste", 371.0), size=84)
tg(S, 430, "Une personne ou une association", W("association", 371.0), "", 32)
tg(S, 510, "Du temps, une écoute, un repas", W("repas", 371.0), "", 32)
tg(S, 590, "Un service, un petit don", W("don", 371.0), "acc", 32)
stk(S, "baton-choisit-un-geste", 1050, 250, 480, 371.7)

S = nxt(382.6)
title(S, ["Étape 3 :", "un [rythme]"], 382.7, "5 minutes", hl=W("rythme", 382.6), size=96)
tg(S, 450, "Par exemple, une fois par mois", W("mois", 382.6), "", 34)
tg(S, 540, "Prier pour cette personne et pour ton regard", W("prie", 382.6), "acc", 30)
stk(S, "calendrier-un-repas", 1100, 260, 440, 383.3)

S = nxt(390.9)
title(S, ["En [couple],", "ensemble"], 391.0, "Si tu es marié", hl=W("conjoint", 390.9), size=92)
tg(S, 450, "Agir ensemble", W("ensemble", 390.9) if False else W("agir", 390.9), "acc", 36)
stk(S, "couple-heureux", 1050, 250, 520, 391.6)

# ================================================================ 08 · Idées fausses
S = nxt(394.5)
title(S, ["Cinq [idées fausses]", "à éviter"], 394.6, "Attention", hl=W("idées", 394.5), size=84)
tg(S, 450, "Elles transforment ce message en poids", W("poids", 394.5), "acc", 30)
stk(S, "drapeau-rouge", 1150, 270, 300, 395.2)

S = nxt(399.5)
title(S, ["Idée fausse 1 :", "« Riches mauvais, pauvres [saints] »"], 399.6, "Non", hl=W("saints", 399.5), size=60)
tg(S, 450, "La richesse n'est pas un péché", W("péché", 399.5), "", 32)
tg(S, 540, "La pauvreté n'est pas une vertu", W("vertu", 399.5), "acc", 32)
stk(S, "balance-juste-coche", 1100, 250, 440, 400.2)

S = nxt(410.0)
title(S, ["Idée fausse 2 :", "« Pauvre = [manque de foi] »"], 410.1, "Non plus", hl=W("manque", 410.0), size=64)
tg(S, 450, "La Bible ne dit jamais cela", W("jamais", 410.0), "", 32)
tg(S, 540, "Des fidèles ont connu le manque", W("fidèles", 410.0), "acc", 32)
stk(S, "baton-patient-calme", 1100, 260, 380, 410.7)

S = nxt(420.2)
title(S, ["Idée fausse 3 :", "« Aider = [paresse] »"], 420.3, "Pas forcément", hl=W("paresse", 420.2), size=80)
tg(S, 450, "Écouter le vrai besoin", W("besoin", 420.2), "", 34)
tg(S, 540, "Accompagner, pas se substituer", W("accompagner", 420.2), "acc", 30)
stk(S, "baton-aide-ecoute", 1100, 250, 500, 420.9)

S = nxt(430.1)
title(S, ["Idée fausse 4 :", "« [Rien] à donner »"], 430.2, "Si", hl=W("rien", 430.1), size=84)
tg(S, 430, "Du temps", W("temps", 430.1), "", 36)
tg(S, 510, "De l'écoute, une compétence", W("compétence", 430.1), "", 34)
tg(S, 590, "Une présence", W("présence", 430.1), "acc", 36)
stk(S, "baton-choisit-un-geste", 1050, 250, 480, 430.8)

S = nxt(439.5)
title(S, ["Idée fausse 5 :", "« Un [autre] s'en occupe »"], 439.6, "Non", hl=W("autre", 439.5), size=68)
tg(S, 450, "La Bible t'appelle aussi", W("appelle", 439.5), "", 34)
tg(S, 540, "Faire ta part", W("part", 439.5), "acc", 36)
stk(S, "baton-ferme-coeur-ouvre", 1100, 220, 440, 440.2)

S = nxt(450.3)
title(S, ["Situation [urgente] ?"], 450.4, "Une précision importante", hl=W("urgente", 450.3), size=92)
tg(S, 430, "Un loyer impayé, des dettes", W("loyer", 450.3), "", 32)
tg(S, 510, "Pas de honte", W("honte", 450.3), "", 36)
tg(S, 590, "Conseiller en budget, association, église", W("église", 450.3), "acc", 28)
stk(S, "couple-conseiller-table", 1050, 250, 560, 451.0)

S = nxt(463.0)
title(S, ["Pense à un [pont]"], 463.1, "Un petit geste", hl=W("pont", 463.0), size=96)
tg(S, 450, "Il ne supprime pas la rivière", W("rivière", 463.0), "", 34)
tg(S, 540, "Il relie deux personnes", W("relie", 463.0), "acc", 34)
stk(S, "pont-deux-berges", 1050, 270, 580, 463.7)

# ================================================================ 09 · Exemple
S = nxt(472.7)
title(S, ["Un exemple :", "[Hélène] et Paul"], 472.8, "Prenons", hl=W("Hélène", 472.7), size=84)
tg(S, 450, "Paul, un homme âgé, vit seul", W("seul", 472.7), "", 32)
tg(S, 540, "Elle l'a toujours salué, sans s'arrêter", W("arrêter", 472.7), "acc", 30)
stk(S, "voisine-voisin-ages", 1000, 260, 640, 473.4)

S = nxt(482.7)
title(S, ["Un soir :", "le [plan]"], 482.8, "20 minutes", hl=W("plan", 482.7), size=92)
tg(S, 450, "Elle écrit ses pensées", W("pensées", 482.7), "", 34)
tg(S, 540, "Un repas une fois par mois", W("mois", 482.7), "acc", 34)
stk(S, "feuille-trois-pensees", 1100, 250, 380, 483.4)

S = nxt(495.6)
title(S, ["Une [amitié]", "se crée"], 495.7, "Au fil des semaines", hl=W("amitié", 495.6), size=96)
tg(S, 450, "Paul hésite, puis accepte", W("accepte", 495.6), "", 34)
tg(S, 540, "Besoin de compagnie plus que d'argent", W("compagnie", 495.6), "acc", 30)
stk(S, "repas-partage-deux", 1000, 270, 600, 496.3)

S = nxt(504.2)
title(S, ["Ce qu'Hélène", "n'a [pas fait]"], 504.3, "Remarque", hl=W("fait", 504.2), size=84)
tg(S, 430, "Pas de grand discours", W("discours", 504.2), "", 34)
tg(S, 510, "Pas de charité de loin", W("loin", 504.2), "", 34)
tg(S, 590, "Une question, une écoute, un repas", W("repas", 508.0), "acc", 32)
stk(S, "repas-partage-deux", 1000, 270, 600, 504.9)

S = nxt(513.7)
title(S, ["Un [exemple],", "pas un témoignage"], 513.8, "À retenir", hl=W("exemple", 513.7), size=78)
tg(S, 450, "Aucune méthode ne garantit un résultat", W("garantit", 513.7), "acc", 30)
stk(S, "colombe", 1100, 280, 300, 514.4, rot=3)

# ================================================================ 10 · Récapitulatif et action
S = nxt(520.0)
title(S, ["L'[essentiel]"], 520.1, "Retenons", hl=520.4, size=96)
stk(S, "livre-croix-ouvert", 1050, 300, 420, 520.2, rot=-3)

S = nxt(522.1)
title(S, ["Cinq [principes]"], 522.2, "À retenir", hl=522.7, size=96)
tg(S, 420, "1 · La même dignité", W("dignité", 522.1), "", 30)
tg(S, 500, "2 · Le respect", W("respect", 522.1), "", 30)
tg(S, 580, "3 · Pas de favoritisme", W("favoritisme", 522.1), "", 30)
tg(S, 660, "4 · Aider avec sagesse", W("sagesse", 522.1), "", 30)
tg(S, 740, "5 · Agir concrètement", W("concrètement", 522.1), "acc", 30)
stk(S, "liste-cinq-etapes", 1250, 260, 400, 522.8, rot=-1)

S = nxt(533.2)
title(S, ["Cinq principes,", "cinq [passages]"], 533.3, "Rappel", hl=W("passage", 533.2), size=84)
tg(S, 420, "Un seul Créateur", W("créateur", 533.2), "", 30)
tg(S, 500, "L'honneur rendu à Dieu", W("honneur", 533.2), "", 30)
tg(S, 580, "Les pauvres, riches en foi", W("foi", 533.2), "", 30)
tg(S, 660, "La bonté qui n'est pas oubliée", W("bonté", 533.2), "", 30)
tg(S, 740, "L'amour qui se voit dans les actes", W("actes", 533.2), "acc", 30)
stk(S, "couple-lit-bible", 1200, 260, 520, 533.9)

S = nxt(544.1)
title(S, ["Simple,", "avec [courage]"], 544.2, "Aucune grande fortune requise", hl=W("courage", 544.1), size=88)
tg(S, 450, "Un peu d'humilité", W("humilité", 544.1), "", 36)
tg(S, 540, "Un peu de courage", W("courage", 544.1), "acc", 36)
stk(S, "baton-patient-calme", 1100, 260, 380, 544.8)

S = nxt(551.4)
title(S, ["Cette semaine :", "le [plan]"], 551.5, "Ton action", hl=W("plan", 551.4), size=90)
tg(S, 440, "Trois pensées", W("pensées", 551.4), "", 36)
tg(S, 520, "Un geste", W("geste", 551.4), "", 36)
tg(S, 600, "Un rythme", W("rythme", 551.4), "acc", 36)
stk(S, "baton-choisit-un-geste", 1050, 250, 480, 552.1)

S = nxt(556.5)
title(S, ["Quel principe", "te manque le [plus] ?"], 556.6, "Et toi", hl=W("manque", 556.5), size=76)
stk(S, "baton-pense", 1150, 230, 260, 557.2)
cta = put(S, 80, 470, '<svg viewBox="0 0 120 100"><path d="M10 12 h100 a8 8 0 0 1 8 8 v46 a8 8 0 0 1 -8 8 h-58 l-22 20 v-20 h-20 a8 8 0 0 1 -8 -8 v-46 a8 8 0 0 1 8 -8 z"/></svg>Réponds en commentaire', "cta")
blur_in(cta, W("commentaire", 556.5) - 0.6, 14)
sfx("click", W("commentaire", 556.5) - 0.6, 0.8)
tg(S, 620, "Abonne-toi", W("abonne", 563.8), "acc", 56)

cam(VOICE_END + 0.2, "all")

# ================================================================ assemble
build(
    chapters=[("01", "Introduction", 0, 69.5), ("02", "Principes 1 et 2", 69.5, 192.0), ("03", "Principes 3 à 5", 192.0, 355.8),
              ("04", "Plan et idées fausses", 355.8, 472.7), ("05", "Exemple", 472.7, 520.0), ("06", "À retenir", 520.0, DUR)],
    suppress=SUP + [(VOICE_END + 0.3, DUR)],
    endcard={"kicker": "Abonne-toi", "title": "Foi et [Finances]", "button": "S'abonner",
             "stickers": [("livre-croix-ferme", 140, 620, 320, -6), ("baton-priere", 1560, 560, 240, 4)]},
    endcard_t=VOICE_END + 0.8,
)
