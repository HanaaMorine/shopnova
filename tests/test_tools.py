from tools import chercher_produit, suivre_commande, recommander, creer_retour


# ----- Outil 1 : chercher un produit -----
def test_chercher_produit_trouve_les_casques():
    assert len(chercher_produit("casque")) == 3

def test_chercher_produit_ignore_les_majuscules():
    assert len(chercher_produit("CASQUE")) == 3

def test_chercher_produit_inconnu():
    assert chercher_produit("tablette") == []


# ----- Outil 2 : suivre une commande (garde-fou email) -----
def test_suivre_commande_bon_email():
    commande = suivre_commande("CMD1003", "emma.dubois@example.com")
    assert commande["client"] == "Emma Dubois"

def test_suivre_commande_mauvais_email_refuse():
    resultat = suivre_commande("CMD1003", "pirate@example.com")
    assert "erreur" in resultat

def test_meme_message_si_commande_inconnue_ou_mauvais_email():
    inconnue = suivre_commande("CMD9999", "emma.dubois@example.com")
    mauvais_email = suivre_commande("CMD1003", "pirate@example.com")
    assert inconnue == mauvais_email


# ----- Outil 3 : recommander -----
def test_recommander_respecte_budget_et_stock():
    for produit in recommander("Audio", 40):
        assert produit["prix"] <= 40
        assert produit["stock"] > 0


# ----- Outil 4 : créer un retour (garde-fous) -----
def test_retour_refuse_si_commande_pas_livree():
    resultat = creer_retour("CMD1003", "emma.dubois@example.com", "Test")
    assert "expédiée" in resultat["erreur"]

def test_retour_refuse_hors_delai():
    resultat = creer_retour("CMD1007", "chloe.richard@example.com", "Test")
    assert "délai" in resultat["erreur"]