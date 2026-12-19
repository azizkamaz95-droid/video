# Grands muscles à colorier (pixels des images d'origine). poly = contour du muscle (sans genou ni tibia).
R = "#E13334"   # rouge : jambes, fessiers, abdos
B = "#3A92FF"   # bleu : haut du corps
S = 0.55        # intensité (douce)
J = {
 # cheville au mur : mollet de la jambe avant
 "v2-a1": [{"color": R, "strength": S, "seeds": [(108, 350)], "poly": [(94, 326), (114, 322), (126, 345), (124, 380), (110, 402), (98, 385), (93, 350)]}],
 # fente : quadriceps avant (sans la rotule) + quadriceps de la cuisse arrière
 "v2-a2": [{"color": R, "strength": S, "seeds": [(120, 280)], "poly": [(90, 268), (110, 262), (140, 262), (165, 272), (168, 290), (140, 296), (110, 296), (92, 288)]},
           {"color": R, "strength": S, "seeds": [(258, 415)], "poly": [(232, 398), (255, 396), (280, 410), (285, 428), (262, 432), (240, 420)]}],
 # squat avec serviette : quadriceps (sans le genou)
 "v2-a5": [{"color": R, "strength": S, "seeds": [(150, 265)], "poly": [(108, 258), (120, 245), (150, 238), (180, 236), (192, 250), (190, 275), (170, 284), (140, 292), (115, 300), (105, 285)]}],
 # squat lent : quadriceps (sans le genou)
 "v2-a6": [{"color": R, "strength": S, "seeds": [(140, 280)], "poly": [(112, 264), (135, 268), (160, 280), (178, 296), (176, 312), (150, 312), (125, 305), (105, 290), (100, 272)]}],
}
